# Erdős Problem #213: partial Lean 4 result (2 of 3 parts)

**Status: PARTIAL.** The Formal Conjectures statement of Erdős Problem #213 (commit `80b5e12`) is *not* proved here. This repository proves 2 of 3 parts of a conditional route to its negation. The third part is open.

## Target

Formal Conjectures `80b5e12`, `FormalConjectures/ErdosProblems/213.lean`: for every n ≥ 4, are there n points in the plane, no three on a line and no four on a circle, with all pairwise distances integers? The route targets the negation, `¬ (∀ n ≥ 4, Erdos213For n)`.

Prior work: Palomar entry [PALOMAR-2026-11-22-000006](https://open-research-index.vercel.app/r/palomar/PALOMAR-2026-11-22-000006) checks seven points (`erdos_213.variants.KK08 : Erdos213For 7`). This repository does not extend that entry.

## What is proved

1. **Reduction to one six-point quotient (Lean-checked).** `Erdos213.from_model` (`Assembly.lean`) and `Erdos213.from_geometry` (`Instantiated.lean`) derive the negated target from a fixed projective model of the six-point quotient and the hypotheses listed below. `Erdos213.transfer` (`Erdos213.lean`) derives it from a uniform bound on such sets.
2. **Nondensity for a projective model (Lean-checked).** `Erdos213.nondensity` (`Instantiated.lean`) holds with no hypotheses beyond those in its statement: for an irreducible projective model X over ℚ, geometrically integral, with `Pair π ∅` (general type), the rational points lie in a proper closed subset. It uses `strong_bombieri_lang` from OpenAI's `OAI.NumberTheory.Vojta.Main`. The conditional chain therefore rests on Bombieri–Lang as proved through Vojta's inequalities in openai/math.

`Erdos213.equation_of_chart`, `Erdos213.from_chart` and `Erdos213.from_chart_finite` connect a dense chart and a finite interpolation argument to the same endpoint.

## What is open

The hypotheses of the chain are not proved for the six-point quotient:

1. **Arithmetic.** A nonzero polynomial P in six variables with rational coefficients, evaluated at (u, conj u), that vanishes on every normalized triple u in `Erdos213.OnCover`. This also requires the fixed model of general type, the dense chart and the rational lifts used in `equation_of_chart`.
2. **Real geometry.** `OpenShapes` for every irreducible real plane curve with a smooth real point, except lines and circles. `OpenImage.lean` proves nonvanishing once that open image is given; `Stabilizer.lean` handles the diagonal eigenvector step.
3. **Intersection.** `Erdos213.CoverData` for that polynomial, by factoring each planar slice and applying Bézout.
4. **Composition.** The arithmetic equation and `PlaneData` supplied to `from_equation` through `curve_step_of_plane_data`.

`Erdos213.from_jets` (`Direct.lean`) replaces items 2–4 by jet hypotheses, which remain open. Item 1 is needed on every route.

## Axioms

All 35 `#print axioms` checks report only `propext`, `Classical.choice` and `Quot.sound` (one check omits `Classical.choice`). Full output: `receipt.txt`. The sources contain no `sorry`, no `axiom` declaration and no `native_decide`.

## Pins and build

- Lean `leanprover/lean4:v4.35.0-rc2` (`lean-toolchain`).
- Mathlib `065356127b1dc0016f66b7283ce0ce2c4055aa55`, built (`lake exe cache get`).
- openai/math `0a7d702ba75db81ba09de7600adeefcd637588c1`, folder `lean/`.
- Formal Conjectures `80b5e12`, for the statement check only.

    ./replay.sh MATHLIB OPENAI_MATH/lean FORMAL_CONJECTURES          # 17 modules
    ./replay.sh MATHLIB OPENAI_MATH/lean FORMAL_CONJECTURES --main   # adds Vojta.Main and Instantiated.lean

`replay.sh` checks both commits and the hash of `OAI/NumberTheory/Vojta/Statements.lean`, then runs `fidelity.py`, which checks that `Erdos213For`, `NonTrilinear` and `Triplewise` match Formal Conjectures `80b5e12` and that the negated target in `FixedCover.lean` matches `erdos_213`. With `--main`, `full.py` checks all 1,266 upstream files of the `Vojta.Main` closure against the pinned commit by git blob hash, applies the two ports and builds the closure.

## OpenAI library and ports

No openai/math file is copied here. The build reads openai/math at the pinned commit. `ports/` holds two proof-only patches that let the closure build at the pins above; statements are unchanged:

- `OAI.NumberTheory.Transcendence.MumfordTate.Refine.Sign.diff`
- `OAI.NumberTheory.Transcendence.Site.Points.diff`

Credit: OpenAI, openai/math (https://github.com/openai/math, Apache-2.0), `OAI.NumberTheory.Vojta.Main`.

## Files

`Erdos213.lean` (statement and `transfer`), `SixPoint.lean`, `Normalize.lean`, `FixedCover.lean` (six-point quotient), `Assembly.lean`, `WeakLang.lean` (model and Bombieri–Lang step), `OpenImage.lean`, `Ambient.lean`, `Stabilizer.lean` (real geometry), `Thin.lean`, `Frame.lean`, `Direct.lean`, `Normals.lean` (jet route), `Quadratic.lean`, `Samples.lean`, `Orders.lean`, `Projection.lean` (chart), `Instantiated.lean` (openai/math connection).

## Authors and license

AI systems (Codex, OpenAI; Claude, Anthropic) wrote the Lean argument in a research process run by CRX. No human mathematician has yet checked the proofs. Max Guillabert (CRX), 13 December 2026.

Apache License 2.0 (`LICENSE`). The definitions `Erdos213For`, `NonTrilinear` and `Set.Triplewise` in `Erdos213.lean` are copied from [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Apache-2.0, © The Formal Conjectures Authors).
