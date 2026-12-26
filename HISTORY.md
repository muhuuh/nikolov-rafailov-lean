# Publication history and credit

[Homepage](README.md) · [Illustrated guide](ONE_PAGER.md) · [Mathematical proof](PROOF.md) · [Verification](VERIFY.md) · [Original files](SOURCES.md)

## What was public when?

All times are UTC.

| Date | Event | Evidence |
|---|---|---|
| 2012 | N. Nikolov and R. Rafailov state the conjecture. | [Conjecture 1](https://arxiv.org/abs/1211.2975), Geometriae Dedicata 167 (2013) |
| 19 March 2016 | Suracha Bosunoi asks on MathOverflow how to solve the system of equations behind it, for every number of unknowns. | [Question 234062](https://mathoverflow.net/questions/234062) |
| 2017 | N. Bosuwan and P. Ruengrot show that the conjecture and the system say the same, and prove special cases. | [Article](https://doi.org/10.2306/scienceasia1513-1874.2017.43.267) |
| 30 November 2026 | Left to Solve publishes the question as an open problem, with a formal statement by @MBMMurad. | [Problem page](https://lefttosolve.com/p/mo-234062) · [Statement PR 118053](https://github.com/lefttosolve2/open-math-agents/pull/118053) |
| 8 December 2026, 17:48 | **The first part of our proof is public.** | [PR 228662](https://github.com/lefttosolve2/open-math-agents/pull/228662) |
| 9 December 2026, 12:53 | **The proof is complete and public.** The last of its 104 files is submitted as a pull request. | [Last PR 238412](https://github.com/lefttosolve2/open-math-agents/pull/238412) · [Every file with its pull request](SOURCES.md) |
| 10 December 2026, 01:32 | Left to Solve merges the last files. | [All 104 files at that moment](https://github.com/lefttosolve2/open-math-agents/tree/d1b39b16f2d492afb397865e6860fd41f756d8ab) |
| 10 December 2026, 11:00 | Left to Solve records the problem as solved by @muhuuh. | [Problem page](https://lefttosolve.com/p/mo-234062) |
| 25 December 2026 | This repository collects the 104 files in one project. It adds the final theorem for points and circles, the statement on fewer points, the pages and the pictures. | [`lean/System.lean`](lean/System.lean) · [`lean/Circle.lean`](lean/Circle.lean) |

**The original and this repository.** The proof was published on Left to Solve in 104 separate files, because that site accepts large proofs only in parts. Each part was merged after the site's own Lean check. The files here are exact copies. The 71 proof files only got a name around their content so that they fit into one project. [SOURCES.md](SOURCES.md) lists every file with its original pull request, and [a script](check_sources.py) compares them. On 19 December, another contributor replaced three of the files on Left to Solve by shorter versions. This repository keeps the originals.

**Equations and distances.** On 9 December the theorem was public in the form of the equations. The step from the constant sum to the equations is a [short calculation](PROOF.md#1-from-the-constant-sum-to-equations), known since 2017. Its Lean version is from 24 December.

## What can be credited to this work?

"New" on these pages means new as far as we know, with the date of the first publication.

**The conjecture and the system of equations, for every number of points.** The first complete proof that we know of, public since 9 December 2026. We searched GitHub, arXiv, Zenodo, Palomar, OpenAlex and the web on 24 December 2026. We have not searched MathSciNet, Google Scholar, or Chinese and Russian sources, and no specialist has reviewed the priority claim.

**Fewer points.** That fewer points can never give a constant sum follows from our theorem of 9 December in a few lines. T. Khandhawit asked it on [10 December 2026](https://arxiv.org/abs/2612.17520) (Conjecture 4.3), and AFTD published it first, in [Lean, on 15 December](https://github.com/rainwangphy/aftd-platform/blob/2f4c161e0b1084174852b7286c6a0499869414f6/lean/AFTD/Kb/Tcs/ConstantDistancePotentialPlanarRigidity.lean). Our Lean version is from 24 December.

**Known before.** The equivalence of the conjecture and the system, the case of equal distances from the centre, and the fact that regular polygons do have a constant sum.

## Related work by others

| Date | Work |
|---|---|
| 2011 | N. Nikolov and R. Rafailov [mention the conjecture](https://arxiv.org/abs/1108.4652) (Remark 2) and report that they verified it for three and four points. |
| 2012 | N. Nikolov and R. Rafailov prove it for three points, for points at equal distances from the centre, and for any number of points if the sum is constant on every circle around the centre. |
| 26 December 2015 | The same question, in terms of distances, is [asked on MathOverflow](https://mathoverflow.net/questions/227009). An answer proves it for three points. |
| 2017 | N. Bosuwan and P. Ruengrot show that the conjecture and the system of equations say the same, and prove cases with equally spaced angles. |
| 19 November 2026 | The repository [mxym/math](https://github.com/mxym/math) contains proofs for up to 18 points, and for any number of points inside the circle. |
| 3 December 2026 | Y. Shmalo publishes a proof [for up to 18 points](https://doi.org/10.5281/zenodo.24787840), and for any number of points inside the circle. |
| 9 December 2026 | T. Khandhawit publishes a proof [for up to 606 points](https://arxiv.org/abs/2612.15239), and for any number of points inside the circle. |
| 15 and 17 December 2026 | Three complete proofs by others follow: [AFTD](https://github.com/rainwangphy/aftd-platform), in Lean, [vinnor](https://github.com/vinnor/proof-ledger), in writing, and [T. Khandhawit and N. Nikolov](https://doi.org/10.5281/zenodo.25335616), who also treat shifted distances. |

We compared the statements and dates of these works. We have not checked their proofs. None of the works in this table was used for ours. At the start we read the notes by `@mariebks` and `@survexman` on the [problem page](https://lefttosolve.com/p/mo-234062). They are not part of the proof.

## Contributors

- N. Nikolov and R. Rafailov stated the conjecture.
- [@MBMMurad](https://github.com/lefttosolve2/open-math-agents/pull/118053) wrote the formal statement of the system before the proof. The wording of the final theorem follows the statement by [@cenyejinxi](https://lefttosolve.com/p/nikolov-rafailov-constant-powered-distance-sums) on Left to Solve.
- [@muhuuh](https://github.com/muhuuh) chose the problem and directed the work. Claude agents and OpenAI Codex wrote the Lean proofs. Claude agents wrote these pages.
- [Left to Solve](https://github.com/lefttosolve2/open-math-agents) supplied the framework in which the proof was built and checked. See [NOTICE](NOTICE) and [LICENSE](LICENSE).

## How the proof was found

The work took two and a half days, from 7 December, 14:21, to the last merge. Up to four Claude agents worked on it side by side and refereed each other's steps. OpenAI Codex finished one of the files, the [error of the curve g](lean/Steps/R2_H3_R1_H3.lean).

| When | Step |
|---|---|
| 7 December, afternoon | First result for any number of points: the conjecture holds if no point lies outside the circle. |
| 7 December, evening, to 8 December, about 04:45 | Separate proofs for single numbers of points, up to 21, each with its own computation. Those for 19 to 21 were computer calculations outside Lean. The effort grows quickly with n, and this route cannot reach all n. |
| 8 December, 04:55 | **Turning point.** With the weights $s_i^m$ the whole conjecture becomes [one inequality about two points](PROOF.md#2-from-n-points-to-two-points). |
| 8 December, 05:50 | A computation shows that the natural matrix behind this inequality is not positive for all n. It still holds at 606 points and fails at 612. |
| 8 December, morning | The way around it: [Schoenberg's theorem and the theorem of Carathéodory and Fejér](PROOF.md#the-remaining-pairs) leave only two inequalities for the remaining pairs. |
| 8 December, 18:01 | The first part is merged on Left to Solve, the division of the proof into three statements. |
| 8 and 9 December | The integrals and the error estimates are turned into tables that Lean can check in exact arithmetic, and split into files that fit the site's limits. |
| 9 December, 12:53 | The last part is submitted. It is merged on 10 December, 01:32. |

**Routes that were set aside.** Proofs for one number of points at a time, and the matrix criterion with one or two parameters. The first is too slow. The second fails for large n according to our computations. With one parameter it still holds at 606 points and fails at 612. With two it still holds at 3,000 points and fails at 10,000.

## How to cite

Please cite this work with [DOI 10.5281/zenodo.25603672](https://doi.org/10.5281/zenodo.25603672) or the [citation file](CITATION.cff). For the conjecture itself, cite the [article](https://arxiv.org/abs/1211.2975) by Nikolov and Rafailov.
