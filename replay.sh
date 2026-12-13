#!/bin/bash
# Usage: replay.sh PATH_TO_MATHLIB PATH_TO_OPENAI_LEAN PATH_TO_FORMAL_CONJECTURES [--main]
set -euo pipefail
cd "$(dirname "$0")"
lib="$(cd "$1" && pwd -P)"
src="$(cd "$2" && pwd -P)"
fc="$(cd "$3" && pwd -P)"
test "$(git -C "$lib" rev-parse HEAD)" = 065356127b1dc0016f66b7283ce0ce2c4055aa55
test "$(git -C "$src" rev-parse HEAD)" = 0a7d702ba75db81ba09de7600adeefcd637588c1
python3 fidelity.py "$fc"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.35.0-rc2 LEAN_NUM_THREADS=1
out=$(mktemp -d)
echo "Build directory $out"
mod=OAI/NumberTheory/Vojta/Statements
mkdir -p "$out/$(dirname "$mod")"
export LEAN_PATH="$out:$lib/.lake/build/lib/lean"
for p in "$lib"/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$p"; done
lean --version
test "$(shasum -a 256 "$src/$mod.lean" | cut -d' ' -f1)" = 3ceeb58dc38e6800f5b726fb16a971051d50b0b2b64a5f67a2b867fb32e1004b
lean -j1 -M6500 -R "$src" -o "$out/$mod.olean" "$src/$mod.lean"
for file in Erdos213 Normalize Orders Normals Stabilizer WeakLang SixPoint FixedCover Assembly OpenImage Ambient Thin Frame Direct Quadratic Samples Projection; do
  echo "$file"
  lean -j1 -M6500 -o "$out/$file.olean" "$file.lean"
done
if [[ "${4:-}" == "--main" ]]; then
  python3 full.py "$src" "$out"
  lean -j1 -M9500 -o "$out/Instantiated.olean" Instantiated.lean
fi
