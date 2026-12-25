# Installs Lean and downloads Mathlib with its prebuilt cache on a GitHub runner.
set -euo pipefail
cd "$RUNNER_TEMP"
curl -sSfL -o elan.tar.gz https://github.com/leanprover/elan/releases/download/v4.5.0/elan-x86_64-unknown-linux-gnu.tar.gz
echo "797beeb1244d07a6887942f85b32b5c03339c5a69adbb24ffa6ca747eb6bd5e4  elan.tar.gz" | sha256sum --check
tar xzf elan.tar.gz
./elan-init -y --default-toolchain "$(cat "$GITHUB_WORKSPACE/lean-toolchain")"
echo "$HOME/.elan/bin" >> "$GITHUB_PATH"
export PATH="$HOME/.elan/bin:$PATH"
git clone --branch v4.33.1 --depth 1 https://github.com/leanprover-community/mathlib4.git mathlib
cd mathlib
lake exe cache get
