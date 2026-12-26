# The Nikolov–Rafailov conjecture · When does a sum of distances never change?

[![Lean check](https://github.com/muhuuh/nikolov-rafailov-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/muhuuh/nikolov-rafailov-lean/actions/workflows/lean.yml)

Choose n points in the plane and walk once around a circle. All the way, measure your distance to each of the n points, raise it to the power 2n − 2, and add up the results. **If this sum never changes, must the n points be the corners of a regular polygon, with the same centre as your circle?**

For three points the power is 4. Take an equilateral triangle whose corners are at distance 1 from the centre, and walk around the circle of radius 2. The sum is 99 everywhere. Move one corner by 15 degrees, and the sum swings between 86.3 and 111.7. In 2012, Nikolai Nikolov and Rafael Rafailov conjectured that only the regular polygon keeps the sum constant, for any number of points.

**The conjecture is true, for every number of points and every circle. The proof is checked by the proof assistant Lean.**

**New in this work** ([what "new" means](HISTORY.md#what-can-be-credited-to-this-work))

**This is the first complete proof that we know of. It has been public since 9 December 2026.**

- **The conjecture for every number of points**, wherever the points lie: inside the circle, on it or outside, at equal or different distances from the centre.
- **The system of equations behind it.** Suracha Bosunoi asked on MathOverflow in 2016 how to solve it. We solve it for every number of unknowns, also when some of them are equal.

We found the proof ourselves, between 7 and 9 December 2026. On Left to Solve, where it was published, it is stated as the equivalent system of equations. The short step from the circle to the equations, known since 2017, was added in Lean on 24 December. This repository contains all original files: [the problem and its solution](https://lefttosolve.com/p/mo-234062) · [first pull request, 8 December](https://github.com/lefttosolve2/open-math-agents/pull/228662) · [last pull request, 9 December](https://github.com/lefttosolve2/open-math-agents/pull/238412) · [all 104 files after the last merge](https://github.com/lefttosolve2/open-math-agents/tree/d1b39b16f2d492afb397865e6860fd41f756d8ab) · [each file with its date](SOURCES.md)

[Illustrated guide](ONE_PAGER.md) · [Full mathematical proof](PROOF.md) · [Verify in Lean](VERIFY.md) · [History and credit](HISTORY.md) · [DOI 10.5281/zenodo.25603672](https://doi.org/10.5281/zenodo.25603672)

[![A point walks around a circle. For the equilateral triangle the sum of the fourth powers of the distances stays at 99. For a triangle with one corner moved by 15 degrees the sum goes up and down between 86.3 and 111.7.](figures/walk.gif)](ONE_PAGER.md)

[Still image](figures/walk.png) · [Recreate the pictures](figures/draw.py)

**Status.** Lean accepted all 104 parts of the proof when they were published in December, and the step from the circle to the equations on 24 December. All files together, in one project, passed the check on a laptop on 24 and 25 December ([record](verification/lean.txt)). The badge above shows the latest check on GitHub. No mathematician has reviewed the pages yet. [What Lean checked](#what-lean-checked) · [What remains open](#what-remains-open)

| Where to start | On this page | Details |
|---|---|---|
| A first encounter | [Three points](#three-points) | [Illustrated guide](ONE_PAGER.md) |
| The mathematics | [The theorem](#the-theorem) · [Why it is hard](#why-it-is-hard) · [How the proof works](#how-the-proof-works) | [Full proof](PROOF.md) |
| Verification | [What Lean checked](#what-lean-checked) · [Map of the files](#map-of-the-files) | [Check it yourself](VERIFY.md) |
| Context | [What remains open](#what-remains-open) · [Earlier work and credit](#earlier-work-and-credit) | [History](HISTORY.md) · [Original files](SOURCES.md) |

## Three points

Walk around the circle of radius 2 and add up powers of the distances to three points. The table shows between which values the sum moves.

| Power | Equilateral triangle, corners at distance 1 | One corner moved by 15° |
|---|---:|---:|
| 2 | **15** everywhere | 13.96 to 16.04 |
| 3 | 37.39 to 38.04 | 34.29 to 41.64 |
| **4** | **99** everywhere | 86.35 to 111.65 |
| 6 | 687 to 783 | 558 to 832 |

You can check the 99 by hand at two places. At one of them the fourth powers are 1, 49 and 49, on the opposite side they are 81, 9 and 9.

For a regular polygon with n corners, the sum is constant at the powers 2, 4, …, 2n − 2 and at no higher even power. **So 2n − 2 is the last power that can work for n points.** At lower powers other arrangements work too. An equilateral triangle together with its centre is not a regular polygon, but its four points give the constant sum 115 at the power 4. At the last power, 6 for four points, only the square is left. [More on the example](ONE_PAGER.md)

## The theorem

**Let $a_1,\ldots,a_n$ be $n\ge3$ different points in the plane, and let $c$ be the centre of a circle with radius $\rho\gt0$. If the sum**

$$
|z-a_1|^{2n-2}+|z-a_2|^{2n-2}+\cdots+|z-a_n|^{2n-2}
$$

**is the same for every point $z$ of this circle, then $a_1,\ldots,a_n$ are the corners of a regular $n$-gon with centre $c$.**

The polygon and the circle of the walk may have different radii. In Lean:

```lean
theorem conjecture (n : ℕ) (hn : 3 ≤ n) (W : Finset ℂ) (hW : W.card = n) (c : ℂ) (ρ : ℝ) (hρ : 0 < ρ)
    (h : ∃ K : ℝ, ∀ z : ℂ, ‖z - c‖ = ρ → ∑ w ∈ W, ‖z - w‖ ^ (2 * n - 2) = K) :
    ∃ u : ℂ, u ≠ 0 ∧ W = regularPolygon n c u
```

Here `W` is the set of points, and `regularPolygon n c u` is the regular polygon with centre `c` and one corner at `c + u`. [Definition](lean/Circle.lean#L160) · [Lean theorem](lean/Circle.lean#L166) · [Version in which points may coincide](lean/Circle.lean#L137)

**A consequence: fewer points can never do it.** At the power 2n − 2, no arrangement of fewer than n points gives a constant sum, unless all of them sit in the centre. This [follows in a few lines](PROOF.md#three-additions) from the theorem. Others published it [before us](#earlier-work-and-credit).

## Why it is hard

**The points may lie at different distances from the centre.** If all distances were equal, the equations would quickly give the regular polygon. The whole difficulty is to rule out every mixture of points far inside, far outside and close to the circle, for every number of points.

**Algebra alone cannot do it.** The constant sum turns into n − 1 equations for complex numbers and their mirror images. If the mirror images are treated as independent unknowns, the statement becomes false, already for three points. The proof has to use inequalities for real lengths.

**The natural method breaks down.** For each n there is a table of numbers, a matrix, that would prove the conjecture if it were positive. In our computations it is positive for up to about 600 points and stops being positive soon after. Our proof needs less than this matrix, and that is why it reaches every n. [Where the difficulty lies](PROOF.md#where-the-difficulty-lies)

## How the proof works

**1. From the walk to equations.** On the circle, the sum is a wave made of n − 1 oscillations and a constant. If it never changes, every oscillation has size zero. This gives n − 1 equations for the points. [Step 1](PROOF.md#1-from-the-constant-sum-to-equations)

**2. From n points to two points.** Combine the equations with suitable weights. The result is a sum over all pairs of points that must be zero. Two points at the same distance from the centre contribute zero or more. For two points at different distances, let $P$ be their contribution. **If $P$ is always positive, there can be no such pair, and all points have the same distance.** The whole conjecture is now one inequality about two points. [Step 2](PROOF.md#2-from-n-points-to-two-points)

[![Contribution P of one pair of points for n = 12, for every angle between them. The nearer point lies on the circle of the walk. At equal distances the curve touches zero. If the other point is 10 percent farther out it never falls below 7.2, at 15 percent never below 17.1.](figures/pairs.png)](PROOF.md#2-from-n-points-to-two-points)

**3. Up to 30 points: exact arithmetic.** For each n up to 30 the matrix from the previous section is positive, and Lean checks this with whole numbers. [Step 3](PROOF.md#3-up-to-30-points)

**4. From 31 points on: three kinds of pairs.** If one distance is at least three times the other, one term of $P$ is larger than all others together. If both points lie very far out or very close to the centre, the matrix is positive after all. For the remaining pairs $P$ splits into three parts. Two classical theorems, by Schoenberg and by Carathéodory and Fejér, show that one part is never negative. The other two are compared with integrals over the interval from 0 to 1, and Lean checks the finitely many numerical estimates that this needs. [Step 4](PROOF.md#4-from-31-points-on)

**5. From equal distances to the polygon.** When all distances are equal, the equations say that the sums of the points, of their squares, and so on up to their (n − 1)st powers are zero. Then the points are the n solutions of $z^n=d$ for one number $d$, and these form a regular polygon. [Step 5](PROOF.md#5-from-equal-distances-to-the-polygon)

## What Lean checked

| Result | Lean theorem | Public since |
|---|---|---|
| The system of equations, for every n | [`system`](lean/System.lean#L81) | 9 December 2026, as [104 files](SOURCES.md) |
| **The conjecture**, for every n ≥ 3 | [`conjecture`](lean/Circle.lean#L166) | 9 December through the equations. The step from the circle to the equations, a [short calculation](PROOF.md#1-from-the-constant-sum-to-equations), is in Lean since 24 December |
| The same for points that may coincide, n ≥ 2 | [`regular_of_constant`](lean/Circle.lean#L137) | 25 December 2026 |
| Fewer points can never give a constant sum | [`all_centre_of_constant`](lean/Circle.lean#L275) | 25 December 2026 |
| The regular n-gon does give a constant sum (this was known) | [`constant_of_regular`](lean/Circle.lean#L196) | 25 December 2026 |

Left to Solve accepts a proof only if it uses nothing but Lean's three standard axioms, `propext`, `Classical.choice` and `Quot.sound`. The final check here tests the same for the theorems above. The statement of the system was written by [@MBMMurad](https://github.com/lefttosolve2/open-math-agents/pull/118053) before the proof existed.

**Not checked by Lean:** the numbers in the examples, the remarks on other powers, the computation that the natural matrix fails beyond about 600 points, and the explanations on these pages. The proof does not use them.

GitHub repeats the check whenever the Lean files change. The badge at the top shows the latest result. [Run it yourself](VERIFY.md) · [Recorded run on a laptop](verification/lean.txt)

## What remains open

For the conjecture itself, nothing. A short proof would still be welcome. The Lean files have 310,000 lines, and most of them are numerical certificates for the pairs in step 4.

If you find an error or an earlier proof, please open an issue.

## Map of the files

| File | Content |
|---|---|
| [ONE_PAGER.md](ONE_PAGER.md) | Illustrated guide for a general audience |
| [PROOF.md](PROOF.md) | The full argument, with links to the Lean theorems |
| [`lean/Circle.lean`](lean/Circle.lean) | Steps 1 and 5, and the final theorems |
| [`lean/System.lean`](lean/System.lean) | All parts joined into one theorem |
| [`lean/Steps/R2_H1.lean`](lean/Steps/R2_H1.lean) | Step 3: up to 30 points |
| [`lean/Steps/R2_H2.lean`](lean/Steps/R2_H2.lean) | Step 2, and step 4 except for the integrals |
| [`lean/Steps/`](lean/Steps) | The other 69 files: integrals and certificates for step 4 ([map](PROOF.md#map-of-the-lean-files)) |
| [`lean/OMAStatements/`](lean/OMAStatements), [`lean/OMAReductions/`](lean/OMAReductions) | The statement of the system, and the 33 files that say how the parts fit together |
| [SOURCES.md](SOURCES.md) | Every original file of 8 and 9 December with its pull request and the date of its merge |
| [VERIFY.md](VERIFY.md) · [verify.py](verify.py) · [verification/](verification/lean.txt) | How to check everything, and the recorded run |
| [HISTORY.md](HISTORY.md) | Dates, credit and how the proof was found |

## Earlier work and credit

- N. Nikolov and R. Rafailov stated the conjecture in [2012](https://arxiv.org/abs/1211.2975) (Geometriae Dedicata 167, 2013). They proved it for three points, for points at equal distances from the centre, and for any number of points if the sum is constant on every circle around the centre.
- N. Bosuwan and P. Ruengrot showed in [2017](https://doi.org/10.2306/scienceasia1513-1874.2017.43.267) that the conjecture and the equations say the same, and proved cases with equally spaced angles.
- Suracha Bosunoi asked for the solution of the equations on [MathOverflow](https://mathoverflow.net/questions/234062) in 2016. Anton Mellit's answer explains why algebra alone is not enough.
- Y. Shmalo (up to 18 points, 3 December 2026) and T. Khandhawit (up to 606 points, 9 December 2026) published partial results. Three complete proofs by others followed ours on 15 and 17 December. [Links](HISTORY.md#related-work-by-others)
- AFTD published the statement on fewer points first, in Lean, on [15 December 2026](https://github.com/rainwangphy/aftd-platform).
- [@muhuuh](https://github.com/muhuuh) chose the problem and directed the work. Claude agents and OpenAI Codex wrote the Lean proofs. Claude agents wrote these pages. [Left to Solve](https://lefttosolve.com/p/mo-234062) accepted the proof on 10 December 2026. [Contributors](HISTORY.md#contributors)

[Dates, evidence and limits of the claims](HISTORY.md)

To cite this work, use [DOI 10.5281/zenodo.25603672](https://doi.org/10.5281/zenodo.25603672) or the [citation file](CITATION.cff). The files are available under the [Apache License 2.0](LICENSE). [Origin of each Lean file](NOTICE)

**More proofs:** [Fejes Tóth's conjecture](https://github.com/muhuuh/fejes-toth-angle-sums) · [Lih–Wang permanent conjecture](https://github.com/muhuuh/lih-wang-permanent) · [Van de Lune–te Riele conjecture](https://github.com/muhuuh/power-sum-ratios-lean) · [Three primes in arithmetic progression](https://github.com/muhuuh/prime-progressions-lean) · [Erdős Problem 967](https://github.com/muhuuh/erdos-967-lean) · [Erdős Problem 122](https://github.com/muhuuh/erdos-122-lean) · [All results](https://github.com/muhuuh/open_math_solved)
