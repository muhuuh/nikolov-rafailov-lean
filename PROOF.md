# Proof of the Nikolov–Rafailov conjecture

[Homepage](README.md) · [Illustrated guide](ONE_PAGER.md) · [Verification](VERIFY.md) · [History and credit](HISTORY.md) · [DOI 10.5281/zenodo.25603672](https://doi.org/10.5281/zenodo.25603672)

**Theorem.** Let $a_1,\ldots,a_n$ be $n\ge3$ different points in the plane, and let $c$ be the centre of a circle with radius $\rho\gt0$. If

$$
|z-a_1|^{2n-2}+\cdots+|z-a_n|^{2n-2}
$$

is the same for every $z$ on this circle, then the points are the corners of a regular $n$-gon with centre $c$.

This page gives the full argument in the order in which it runs. Every step links to the Lean theorem that proves it. Steps 1, 2 and 5 are short and complete here. Steps 3 and 4 contain numerical certificates, and the page says what is computed and where.

| Step | What happens |
|---|---|
| [1](#1-from-the-constant-sum-to-equations) | The constant sum becomes $n-1$ equations |
| [2](#2-from-n-points-to-two-points) | The equations reduce to one inequality for two points |
| [3](#3-up-to-30-points) | This inequality for $n\le30$ |
| [4](#4-from-31-points-on) | This inequality for $n\ge31$ |
| [5](#5-from-equal-distances-to-the-polygon) | Equal distances give the regular polygon |

**Notation.** We move $c$ to $0$ and scale the circle to radius $1$. Points of the plane are complex numbers. Throughout, $m=n-1$, $s_j=|a_j|^2$ and $a_j=\sqrt{s_j}\thinspace e^{i\theta_j}$.

## 1. From the constant sum to equations

On the circle $|w|=1$ we have $|w-a|^2=(w-a)(w^{-1}-\bar a)$. So

$$
|w-a|^{2m}=(w-a)^m\,(w^{-1}-\bar a)^m .
$$

This is a polynomial in $w$ and $w^{-1}$. Multiply out and collect the terms with $w^{-k}$ for $1\le k\le m$. Their coefficient is

$$
(-1)^k\,a^k\,Q_k(|a|^2),\qquad Q_k(x)=\sum_{p=0}^{m-k}\binom mp\binom m{p+k}x^p .
$$

If the sum over all points is constant on the circle, its coefficients at $w^{-1},\ldots,w^{-m}$ vanish. This gives the **system of equations**

$$
\sum_{j=1}^n Q_k(|a_j|^2)\,a_j^k=0\qquad(k=1,\ldots,n-1).\qquad\text{(1)}
$$

The coefficients at $w^k$ are the complex conjugates, so (1) says exactly that the sum is constant. N. Bosuwan and P. Ruengrot published this equivalence in 2017. MathOverflow question 234062 asks for the solutions of (1).

Lean: [coefficient of one point](lean/Circle.lean#L26) · [the system](lean/Circle.lean#L51)

## 2. From n points to two points

Put $\varphi_k(s)=s^{k/2}Q_k(s)$. Then (1) reads $\sum_j\varphi_k(s_j)e^{ik\theta_j}=0$.

**One point as the observer.** Fix a point $a_i\ne0$. Divide equation $k$ by $\varphi_k(s_i)e^{ik\theta_i}$, take the real part, multiply by $2(n-k)$ and add over $k$. The term $j=i$ contributes $2\sum_k(n-k)=n(n-1)$. We spread this number over the other $n-1$ points and get

$$
\sum_{j\ne i}\Bigl[n+2\sum_{k=1}^{m}(n-k)\,\frac{\varphi_k(s_j)}{\varphi_k(s_i)}\cos k(\theta_j-\theta_i)\Bigr]=0.\qquad\text{(2)}
$$

**All observers together.** Multiply (2) by the weight $s_i^m$ and add over all $i$ with $a_i\ne0$. Now each pair of points appears twice, once from each side. Take a pair with $s_i=e^a$, $s_j=e^b$, $a\le b$, and write $\tau=b-a$ and $\theta=\theta_j-\theta_i$. For $a\lt b$ let

$$
Y_k=\frac{k-m}2+\frac{\log Q_k(e^b)-\log Q_k(e^a)}{\tau}\qquad(1\le k\le m).
$$

The two contributions add up to $2\sqrt{s_i^m s_j^m}\cdot P(\theta)$ with

$$
P(\theta)=n\cosh\frac{m\tau}2+2\sum_{k=1}^{m}(n-k)\cosh(\tau Y_k)\cos k\theta .\qquad\text{(3)}
$$

A point at the centre has $\varphi_k(0)=0$. It contributes $n\thinspace s_i^m\gt0$ for every observer $i$.

**What this gives.** The total is zero. For two points at the same distance, $\tau=0$ and

$$
P(\theta)=n+2\sum_{k=1}^{m}(n-k)\cos k\theta=\Bigl|\sum_{p=0}^{n-1}e^{ip\theta}\Bigr|^2\ge0 .
$$

> **Pair criterion.** If $P(\theta)\gt0$ for all $a\lt b$ and all $\theta$, then all points have the same distance from the centre.

Indeed, a pair with different distances, or a point at the centre next to one that is not, would make the total positive.

**The conjecture for $n$ points is now one inequality for two points.** It involves two distances and one angle, whatever $n$ is. Replacing all points by their mirror images in the circle, $a\mapsto1/\bar a$, exchanges $(a,b)$ and $(-b,-a)$ and leaves $P$ unchanged. So we may assume $a+b\ge0$, which means $|a|\le b$.

[![Contribution P of one pair of points for n = 12, for every angle between them. The nearer point lies on the circle of the walk. At equal distances the curve touches zero. If the other point is 10 percent farther out it never falls below 7.2, at 15 percent never below 17.1.](figures/pairs.png)](figures/draw.py)

Lean: [identity (2)](lean/Steps/R2_H2.lean#L2731) · [the pair form](lean/Steps/R2_H2.lean#L2994) · [the function P](lean/Steps/R2_H2.lean#L4101) · [the pair criterion](lean/Steps/R2_H2.lean#L5171)

### Three points, complete

For $n=3$ we have $m=2$, $Q_1(x)=2+2x$ and $Q_2(x)=1$. So $Y_2=0$ and $|Y_1|\le\frac12$. With $C=\cos\theta$ and $y=\cosh(\tau Y_1)\le\cosh\frac\tau2$,

$$
P(\theta)=3\cosh\tau+4yC+2(2C^2-1)\ge3\cosh\tau-2-y^2\ge\tfrac52(\cosh\tau-1)\gt0 .
$$

The first estimate is the minimum over $C$, the second uses $\cosh^2\frac\tau2=\frac12(\cosh\tau+1)$. So three points with a constant sum of fourth powers form an equilateral triangle. For larger $n$ the cosines can add up in many more ways, and the rest of the proof is about controlling them.

## Where the difficulty lies

**Different distances.** If all $s_j$ are equal, (1) becomes $\sum_j a_j^k=0$ and [step 5](#5-from-equal-distances-to-the-polygon) finishes the proof in a few lines. Everything else is needed to exclude different distances.

**Inequalities are unavoidable.** Replace $a_j$ and $\bar a_j$ by independent unknowns. Then the statement is false already for $n=3$, as Anton Mellit showed in his [answer on MathOverflow](https://mathoverflow.net/questions/234062). So no purely algebraic manipulation of (1) can work.

**The matrix criterion is not true for all n.** The derivative of the exponents in (3) is

$$
\nu_k(\sigma)=\frac{k-m}2+\frac{\sigma Q_k'(\sigma)}{Q_k(\sigma)},
$$

and $Y_k$ is its average over $\sigma=e^u$, $a\le u\le b$. Consider the symmetric $n\times n$ matrix $T(\sigma)$ whose entry in row $p$ and column $q$ is $\frac m2$ for $p=q$ and $\nu_{|p-q|}(\sigma)$ otherwise. If $T(\sigma)$ is positive definite for every $\sigma\ge1$, then $P\gt0$ ([step 3](#3-up-to-30-points)). In our numerical computation the smallest eigenvalue of $T(\sigma)$, divided by $\frac m2$, is about $+0.0008$ for $n=606$ and $-0.0062$ for $n=612$, near $\sigma=3.3$. T. Khandhawit reports that his matrix criterion first fails at $n=607$. The proof below uses $T(\sigma)$ only where it is positive definite. In the remaining region it proves $P\gt0$ directly, and that is all the pair criterion needs. These eigenvalues are not used in the proof.

## 3. Up to 30 points

**From the matrix to P.** Expand the hyperbolic cosines in (3) in powers of $\tau$. The coefficient of $\tau^{2j}/(2j)!$ is

$$
E_j(\theta)=nY_0^{2j}+2\sum_{k=1}^{m}(n-k)\,Y_k^{2j}\cos k\theta,\qquad Y_0=\frac m2 .
$$

This is the value of a quadratic form at the vector with the entries $e^{ip\theta}$, where $p=0,\ldots,n-1$. The matrix of the form has the entries $Y_{|p-q|}^{2j}$. The numbers $Y_k$ are averages of $\nu_k$, and $\nu_k(1/\sigma)=-\nu_k(\sigma)$ cancels the part of the interval with $u\lt0$. So the matrix with entries $Y_{|p-q|}$ is an average of matrices $T(\sigma)$ with $\sigma\ge1$, plus a nonnegative multiple of the identity. If the $T(\sigma)$ are positive definite, then by Schur's product theorem so are all entrywise powers. Hence $E_j\ge0$ for all $j$ and $E_1\gt0$, which gives $P\gt0$.

**The computation.** For each $n$ from 2 to 30, Lean's kernel proves that $T(\sigma)$ is positive definite for every $\sigma\ge1$. It runs Levinson's recursion in whole numbers on a finite grid of values $\sigma$, and an error estimate covers the values in between and the limit $\sigma\to\infty$. For 14 points, for example, the grid has 16 values.

Lean: [the matrix statement](lean/Steps/R2_H1.lean#L846) · [all cases up to 30](lean/Steps/R2_H1.lean#L4884) · [conclusion for these n](lean/Steps/R2_H1.lean#L4917)

## 4. From 31 points on

Now $m\ge30$, $a\lt b$ and $a+b\ge0$. Every pair falls into at least one of three classes.

### Long pairs

Let $\tau\ge2\ln3$. This means that one point is at least three times as far from the centre as the other. Then the first term of (3) alone is larger than all others together, so $P\gt0$. [Lean](lean/Steps/R2_H2.lean#L5352)

### Far out or close to the centre

Let $m^3\le\frac{13}{25}e^{2|a|}$. If $a$ is negative, the pair is already a long pair. Otherwise both points are very far out. By the mirror symmetry, this also covers two points very close to the centre. Here the matrices $T(\sigma)$ that occur are positive definite after all. The proof separates the sum of the coordinates of a vector from the rest, as in a Schur complement, and works for every $m\ge30$. [Lean](lean/Steps/R2_H2.lean#L5477)

### The remaining pairs

In all other cases $\tau\lt2\ln3$ and

$$
\frac{m}{\sinh(b/2)}\ge\frac23\Bigl(\frac{13}{25}m\Bigr)^{1/4}.\qquad\text{(4)}
$$

[Lean](lean/Steps/R2_H2.lean#L5518)

**Splitting the hyperbolic cosine.** For every $y$,

$$
\cosh y=1+\chi(y)+\tfrac12(e^y-1-y),\qquad \chi(y)=\tfrac12(y-1+e^{-y}).
$$

Insert this into (3). Then $P=D+Q+H$. Here $D$ is the nonnegative sum from equal distances, and

$$
Q(\theta)=n\chi(\tau Y_0)+2\sum_{k=1}^m(n-k)\chi(\tau Y_k)\cos k\theta .
$$

**One inequality controls the part H.** If $E_1\ge0$, then $H\ge0$. Indeed, Taylor's formula with integral remainder gives

$$
H(\theta)=\frac12\int_0^\tau(\tau-r)\Bigl[nY_0^2e^{rY_0}+2\sum_{k=1}^m(n-k)Y_k^2e^{rY_k}\cos k\theta\Bigr]dr .
$$

The differences $Y_0-Y_{|p-q|}$ form a conditionally negative definite matrix. By Schoenberg's theorem the matrix with entries $e^{-r(Y_0-Y_{|p-q|})}$ is positive semidefinite for every $r\ge0$. The theorem of Carathéodory and Fejér says that the coefficients of a nonnegative cosine sum may be multiplied by the entries of such a matrix, and the sum stays nonnegative. Apply this to $E_1$. The bracket is then at least zero, and so is $H$.

Lean: [the split](lean/Steps/R2_H2.lean#L6722) · [conditional negativity](lean/Steps/R2_H2.lean#L6334) · [Schoenberg](lean/Steps/R2_H2.lean#L6440) · [Carathéodory and Fejér](lean/Steps/R2_H2.lean#L7964) · [the bound for P](lean/Steps/R2_H2.lean#L6738)

**What is left.** For the remaining pairs two inequalities suffice:

$$
E_1(\theta)\ge0\quad\text{and}\quad D(\theta)+Q(\theta)\gt0\qquad\text{for all }\theta.\qquad\text{(5)}
$$

For some of these pairs the first term of (3) is again larger than all others together, and (5) is not needed. [Lean: the exact statement](lean/OMAReductions/R_mo_234062_R2.lean#L45)

### From sums to integrals

Fix $u\gt0$ and put $\alpha=1/\sinh(u/2)$. For large $m$ the numbers $\nu_k(e^u)$ follow a smooth curve, $\nu_k(e^u)\approx\frac m2\thinspace g(k/m)$ with

$$
g(t)=\Bigl(\sqrt{1+\alpha^2}-\sqrt{\alpha^2+t^2}\Bigr)\Bigl(1+\frac{\alpha^2}{2m(\alpha^2+t^2)}\Bigr).
$$

**The error is explicit.** For $m\ge30$ and $1\le k\lt m$ it is at most

$$
\frac{2}{25}\cdot\frac{1}{m\sqrt{\alpha^2+(k/m)^2}} .
$$

The derivative of $\nu_k(e^u)$ in $u$ lies between 0 and a similar explicit bound. [Lean](lean/Steps/R2_H3_R1_H3.lean#L1395)

**Poisson summation.** Let $F$ be a smooth function on $[0,1]$ with $F(1)=0$. If $\int_0^1F(t)\cos(\xi t)\thinspace dt\ge0$ for all real $\xi$, then

$$
F(0)+2\sum_{k=1}^{m-1}F(k/m)\cos k\theta\ge0\qquad\text{for all }\theta .
$$

[Lean](lean/OMAReductions/R_mo_234062_R2_H3_R1.lean#L443)

Since $n-k=n\bigl(1-\frac m{m+1}\cdot\frac km\bigr)$, both sums in (5) have this form up to the explicit errors. So two families of integrals must be nonnegative, for $m\ge30$, for $\alpha\gt0$ with $2025\thinspace \alpha^4m^3\ge208$, and for all real $\xi$.

**Integral 1** belongs to $E_1$.

$$
\int_0^1\Bigl(1-\frac m{m+1}t\Bigr)g(t)^2\cos(\xi t)\,dt\ge0 .
$$

**Integral 2** belongs to $Q$. Let $h_z(y)=\frac12y^2$ for $y\le z$ and $h_z(y)=zy-\frac12z^2$ for $y\gt z$. This is Huber's function. Because $y-1+e^{-y}=\int_0^\infty h_z(y)e^{-z}\thinspace dz$, the function $\chi$ is a mixture of Huber functions. It is enough that for every level $0\lt z\le g(0)$

$$
\int_0^1\Bigl(1-\frac m{m+1}t\Bigr)h_z(g(t))\cos(\xi t)\,dt\ge0 .
$$

For $|\xi|\le\frac{157}{50}\lt\pi$ both are elementary, because the factor in front of the cosine is nonnegative and decreasing. For larger $\xi$, two integrations by parts turn them into estimates for the curvature of the integrand. The range of $\alpha$ is cut into 13 pieces for integral 1 and 23 pieces for integral 2. In each piece Lean's kernel checks a finite table in exact arithmetic, and a proved error estimate extends it to all real values in between.

**Putting the pieces together.** Three small errors remain: the error of the curve $g$, the difference between $Y_k$ and $\nu_k$ at a single $u$, and the term with $k=0$. The last one works in our favour, because $\frac m2$ is larger than $\frac m2g(0)$, and this gain covers the two losses. Lean checks that in whole numbers for $30\le m\le30000$, in 31 files, and proves it by a general estimate for $m\ge30001$. [Lean: the general estimate](lean/Steps/R2_H3_R1_H4_R1_H4.lean#L2268) · [Lean: from the four parts to (5)](lean/OMAReductions/R_mo_234062_R2_H3_R1.lean#L2939)

So $P\gt0$ for all pairs with different distances and for every $n\ge31$. With step 3, the pair criterion now holds for every $n\ge2$.

## 5. From equal distances to the polygon

By the pair criterion all $s_j$ are equal to one number $s$.

**All points at the centre.** This is the case $s=0$. This is impossible for different points.

**All points on one circle.** This is the case $s\gt0$. Then $Q_k(s)\gt0$, and (1) says $a_1^k+\cdots+a_n^k=0$ for $k=1,\ldots,n-1$. By Newton's identities the elementary symmetric polynomials $e_1,\ldots,e_{n-1}$ of the points vanish. This is the solution of the system (1). Hence

$$
(z-a_1)(z-a_2)\cdots(z-a_n)=z^n-d
$$

for one number $d$. The $a_j$ are the solutions of $z^n=d$ with $d\ne0$. These are $n$ different points, one of them being $u$ and the others $u\thinspace e^{2\pi ik/n}$, so they form a regular $n$-gon around $0$. Undoing the shift and the scaling proves the theorem.

Lean: [equal distances](lean/Steps/R2_H2.lean#L218) · [the product](lean/Circle.lean#L76) · [the polygon](lean/Circle.lean#L94) · [the conjecture](lean/Circle.lean#L166)

## Three additions

**Points that coincide.** The proof never uses that the points are different, except to exclude that all of them sit at the centre. So for every $n\ge2$, a list of $n$ points with a constant sum either has all points at $c$ or is a regular $n$-gon with centre $c$. [Lean](lean/Circle.lean#L137)

**Fewer points.** Let $r\lt n$, and let the sum of the $(2n-2)$-th powers of the distances to $r$ points be constant on a circle. Then all $r$ points are at its centre. To see this, add $n-r$ points at the centre. Each adds a constant, so the $n$ points still have a constant sum at the power $2n-2$. At least one of them is at the centre, so they are not a regular polygon, and by the previous statement all of them are at the centre. AFTD published this first, in Lean, on 15 December 2026. [Our Lean version](lean/Circle.lean#L275)

**The converse, which was known.** For a regular $n$-gon the coefficient at $w^{-k}$ contains the sum $\sum_ja_j^k$, and this is zero for $1\le k\le n-1$. So the sum of the powers is constant on every circle with the same centre. [Lean](lean/Circle.lean#L196)

## Map of the Lean files

The proof on Left to Solve was built as a tree. A reduction says how a statement follows from smaller ones, and a step proves one of the small ones. The file names give the place in the tree. `R2_H1`, for example, proves the first hypothesis of the reduction `R2`.

| Files | Content |
|---|---|
| [`OMAStatements/S_mo_234062.lean`](lean/OMAStatements/S_mo_234062.lean) | The statement of the system (1) |
| [`OMAReductions/R_mo_234062_R2.lean`](lean/OMAReductions/R_mo_234062_R2.lean) | The three parts: $n\le30$, the reduction to (5) for $n\ge31$, and (5) |
| [`Steps/R2_H1.lean`](lean/Steps/R2_H1.lean) | Step 3 |
| [`Steps/R2_H2.lean`](lean/Steps/R2_H2.lean) | Steps 2, 4 and 5 up to (5) |
| [`OMAReductions/R_mo_234062_R2_H3_R1.lean`](lean/OMAReductions/R_mo_234062_R2_H3_R1.lean) | Poisson summation, and how (5) follows from the four parts below |
| `Steps/R2_H3_R1_H1_…` (13 files) | Integral 1 |
| `Steps/R2_H3_R1_H2_…` (23 files) | Integral 2 |
| [`Steps/R2_H3_R1_H3.lean`](lean/Steps/R2_H3_R1_H3.lean) | The error of the curve $g$ |
| `Steps/R2_H3_R1_H4_…` (32 files) | The remaining errors, 31 files for $m\le30000$ and one for all larger $m$ |
| the other 31 files in [`OMAReductions`](lean/OMAReductions) | Cutting the ranges of $\alpha$ and $m$ into pieces |
| [`System.lean`](lean/System.lean) | All of this as one theorem |
| [`Circle.lean`](lean/Circle.lean) | Steps 1 and 5 for points and circles, and the three additions |

In the files $n$ is called `N`, and $m$ is `N - 1`. Comments in the original files are working notes from December 2026, and some of them speak of drafts or open steps. What counts is that Lean accepts the final theorem without any gap. [How to check that](VERIFY.md)
