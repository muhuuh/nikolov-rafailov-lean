# Check the proof yourself

[Homepage](README.md) · [Illustrated guide](ONE_PAGER.md) · [Mathematical proof](PROOF.md) · [History and credit](HISTORY.md)

## Choose a check

| Goal | Start here |
|---|---|
| Read the statements | [The conjecture](lean/Circle.lean#L166) · [The system of equations](lean/OMAStatements/S_mo_234062.lean#L29) |
| See the automatic check | [Latest runs on GitHub](https://github.com/muhuuh/nikolov-rafailov-lean/actions/workflows/lean.yml) · [What it does](#automatic-check-on-github) |
| Read the recorded results | [Local run](verification/lean.txt) · [The checks of December, file by file](SOURCES.md) |
| Confirm that the files are the originals | [Compare the files](#compare-the-files-with-the-originals) |
| Run Lean on your computer | [Instructions](#run-lean) |
| See what comes next | [Not yet done](#not-yet-done) |

## What has been checked

| Part | Checked by Lean | Result |
|---|---|---|
| The 104 files of the original proof, each on its own | 8 to 10 December 2026, by Left to Solve before each merge | Accepted. [Pull requests](SOURCES.md) |
| [`Circle.lean`](lean/Circle.lean), from the circle to the equations and from the equations to the polygon | 24 December 2026, on a laptop | Accepted, on top of the theorem that the 104 files prove |
| All files together in this project | 24 and 25 December 2026, on a laptop | Accepted. [Record of the run](verification/lean.txt) |
| The same again | [On GitHub](https://github.com/muhuuh/nikolov-rafailov-lean/actions/workflows/lean.yml), after every change of the Lean files | See the badge on the [homepage](README.md) |

**Three axioms.** Lean reports for each final theorem which axioms it uses. The allowed ones are `propext`, `Classical.choice` and `Quot.sound`. A gap in the proof would show up in this list as `sorryAx`.

**Why does a statement file contain** `sorry`? Left to Solve keeps the statement of a problem apart from its proof. The file [`S_mo_234062.lean`](lean/OMAStatements/S_mo_234062.lean) only says what has to be proved. The script checks that our theorem has exactly this type and does not use the placeholder.

## Run Lean

You need Git, [Elan](https://github.com/leanprover/elan) and Python 3.10 or later, about 10 GB of disk space and 16 GB of memory. The files are large. A full run takes many hours on a laptop. The option `--jobs 2` compiles two files at a time and needs more memory.

```bash
git clone --config core.autocrlf=false https://github.com/muhuuh/nikolov-rafailov-lean.git
cd nikolov-rafailov-lean
elan toolchain install leanprover/lean4:v4.33.1
git clone --config core.autocrlf=false --branch v4.33.1 --depth 1 https://github.com/leanprover-community/mathlib4.git ../mathlib-nr
(cd ../mathlib-nr && lake exe cache get)
python3 verify.py ../mathlib-nr
```

On Windows, use `python -X utf8 verify.py PATH_TO_MATHLIB`. The results are kept in the folder `build`, so an interrupted run continues where it stopped. To look at one part only, name it, for example `python3 verify.py ../mathlib-nr --only Steps.R2_H2`.

**What the script does.** [verify.py](verify.py) compares the checksum of every Lean file with [sources.json](sources.json), compiles the statement, the 33 reductions, the 71 steps, `System.lean` and `Circle.lean`, checks that the theorem `system` has the type of the original statement, and reads Lean's list of axioms.

## Compare the files with the originals

```bash
python3 check_sources.py
python3 check_sources.py --online
```

The first command checks the files against the recorded checksums. The second one also asks GitHub for the version of each file in the [public commit of 10 December 2026](https://github.com/lefttosolve2/open-math-agents/tree/d1b39b16f2d492afb397865e6860fd41f756d8ab) and compares them.

A proof file here differs from its original in three lines only. They put its content into a namespace, for example `Step_R2_H2`, because all original files use the same name `OMA.solution` for their result. The script removes these lines and compares the rest byte by byte.

## Automatic check on GitHub

GitHub runs the same script on fresh Linux machines whenever the Lean files, the script or the workflow change. It first compares every file with the original of 10 December. Then it compiles the statement and the 33 reductions, and each of the 71 proof files in a job of its own. The last job joins all parts and checks the final theorems, the type of the statement and the axioms. A green badge on the [homepage](README.md) means that the latest run passed. [Workflow](.github/workflows/lean.yml)

## Pinned versions

| Component | Version |
|---|---|
| Lean | `leanprover/lean4:v4.33.1` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` (tag `v4.33.1`) |
| Original files on Left to Solve | commit `d1b39b16f2d492afb397865e6860fd41f756d8ab` |

## What the check covers

Lean checks that the theorems follow from its axioms. Whether the formal statement says what the text says is for a human reader to judge. The [statement of the conjecture](lean/Circle.lean#L166) is short, and it uses only one definition of its own, the [regular polygon](lean/Circle.lean#L160). The pictures and the numerical values on the pages are illustrations and not part of the proof.

## Not yet done

- A review by a mathematician.
- A second pass over the compiled files, with the replay tool `leanchecker` that comes with Lean or with a separate checker such as [nanoda](https://github.com/ammkrn/nanoda_lib) or [lean4lean](https://github.com/digama0/lean4lean).
