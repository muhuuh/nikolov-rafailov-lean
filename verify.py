"""Check the proof of the Nikolov-Rafailov conjecture with a local Mathlib build.

python verify.py PATH_TO_MATHLIB                   compile everything, check the statement and the axioms
python verify.py PATH_TO_MATHLIB --only MODULE     compile one module and what it imports, e.g. Steps.R2_H2
python verify.py PATH_TO_MATHLIB --jobs 2          compile two files at a time (needs more memory)
python verify.py --list                            print the names of the 71 step modules as JSON

Results are kept in build/, so an interrupted run continues where it stopped.
"""
import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parent
LEAN, BUILD = ROOT / "lean", ROOT / "build"
TOOLCHAIN = "leanprover/lean4:v4.33.1"
MATHLIB = "0df444a360eaa60ab8c11dca51a86af692955474"
GUARD = """import Circle
example : type_of% @OMA.S_mo_234062.main := NikolovRafailov.system
#print axioms NikolovRafailov.system
#print axioms NikolovRafailov.conjecture
#print axioms NikolovRafailov.regular_of_constant
#print axioms NikolovRafailov.constant_of_regular
#print axioms NikolovRafailov.all_centre_of_constant
"""
RESULTS = ["system", "conjecture", "regular_of_constant", "constant_of_regular", "all_centre_of_constant"]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def imports(text):
    return re.findall(r"^import (\S+)", text, re.M)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mathlib", nargs="?")
    parser.add_argument("--only")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()

    recorded = {r["file"]: r["sha256"] for r in json.loads((ROOT / "sources.json").read_text("utf-8"))["files"]}
    source, needs = {}, {}
    for file, digest in recorded.items():
        data = (LEAN / file).read_bytes()
        require(hashlib.sha256(data).hexdigest() == digest, "Changed input: " + file)
        name = file[:-5].replace("/", ".")
        source[name], needs[name] = data, imports(data.decode("utf-8"))
    if args.list:
        print(json.dumps(sorted(n for n in source if n.startswith("Steps."))))
        return
    require(args.mathlib, "Usage: python verify.py PATH_TO_MATHLIB")
    lib = Path(args.mathlib).resolve()
    require((lib / ".lake/build/lib/lean/Mathlib.olean").is_file(), "Build the Mathlib cache first. See VERIFY.md.")
    revision = subprocess.check_output(["git", "-C", str(lib), "rev-parse", "HEAD"]).decode().strip()
    require(revision == MATHLIB, "Unexpected Mathlib revision " + revision)

    # A Mathlib checkout may be standalone or a Lake dependency.
    packages = lib.parent if lib.parent.name == "packages" else lib / ".lake/packages"
    paths = [BUILD, lib / ".lake/build/lib/lean"]
    for package in json.loads((lib / "lake-manifest.json").read_text("utf-8"))["packages"]:
        path = packages / package["name"] / ".lake/build/lib/lean"
        if path.is_dir():
            paths.append(path)
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, paths)), ELAN_TOOLCHAIN=TOOLCHAIN)

    def lean(*command):
        run = subprocess.run(["lean", *command], cwd=LEAN, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        output = run.stdout.decode("utf-8", errors="replace")
        require(run.returncode == 0, output[-5000:])
        return output

    version = lean("--version").strip()
    require("version 4.33.1" in version, version)
    print(version, "\nMathlib", revision, flush=True)

    # The key of a module depends on its text and on everything it imports.
    keys = {}

    def key(name):
        if name not in keys:
            parts = [TOOLCHAIN, MATHLIB, hashlib.sha256(source[name]).hexdigest()]
            keys[name] = hashlib.sha256("\n".join(parts + [key(n) for n in needs[name] if n in source]).encode()).hexdigest()
        return keys[name]

    def wanted(name, seen):
        if name in source and name not in seen:
            for other in needs[name]:
                wanted(other, seen)
            seen.append(name)
        return seen

    todo = []
    for name in [args.only] if args.only else list(source):
        require(name in source, "Unknown module " + name)
        wanted(name, todo)

    def compile_one(name):
        base = BUILD / name.replace(".", "/")
        mark = base.with_suffix(".key")
        if base.with_suffix(".olean").is_file() and mark.is_file() and mark.read_text() == key(name):
            return name, None
        base.parent.mkdir(parents=True, exist_ok=True)
        started = time.monotonic()
        lean("-o", str(base.with_suffix(".olean")), name.replace(".", "/") + ".lean")
        mark.write_text(key(name))
        return name, round(time.monotonic() - started)

    started, done, running = time.monotonic(), set(), {}
    with ThreadPoolExecutor(args.jobs) as pool:
        while len(done) < len(todo):
            for name in todo:
                if len(running) < args.jobs and name not in done and name not in running.values() \
                        and all(n in done for n in needs[name] if n in source):
                    running[pool.submit(compile_one, name)] = name
            finished, _ = wait(running, return_when=FIRST_COMPLETED)
            for future in finished:
                running.pop(future)
                name, seconds = future.result()
                done.add(name)
                print(f"{len(done)}/{len(todo)} {name}", "already compiled" if seconds is None else f"{seconds} s", flush=True)

    if not args.only:
        (BUILD / "Guard.lean").write_text(GUARD, "utf-8")
        output = lean(str(BUILD / "Guard.lean"))
        print("The theorem system has the type of the original statement.")
        for name in RESULTS:
            found = re.findall(rf"'NikolovRafailov\.{name}' depends on axioms:\s*\[([^\]]*)\]", output)
            require(len(found) == 1, output[-1500:])
            axioms = {x.strip() for x in found[0].split(",")}
            require(axioms == {"propext", "Classical.choice", "Quot.sound"}, name + " " + repr(axioms))
            print(name + ":", ", ".join(sorted(axioms)))
    print("Elapsed seconds:", round(time.monotonic() - started))


if __name__ == "__main__":
    main()
