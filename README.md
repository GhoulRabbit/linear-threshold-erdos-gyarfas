# The linear threshold in the Erdős–Gyárfás problem

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 27 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

The limiting coefficient at the linear threshold in the Erdős–Gyárfás problem exists for every clique order and label size. In particular the coefficients of f(n,6,12) and f(n,7,17) are 5/6 and 121/133.

The [preprint statement](https://arxiv.org/pdf/2309.00182v2#page=13) concerns ordinary edge colors. We extend the limit theorem to [set-colorings](https://arxiv.org/abs/2612.01688). The count of unused vertex–color pairs leads to a sharp construction with 133 edges at order seven.

## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

The [verification notes](VERIFICATION.md) explain the [six-vertex checks](check.py) and [seven-vertex checks](check_seven.py), including the enumeration and constructions. See the [recorded output](checks.txt).

## Problem and version links

[Bennett, Cushman and Dudek, Conjecture 21 (Conjecture 1 in the preprint)](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i1p16/pdf/#page=16) · [Paper page](https://ghoulrabbit.github.io/linear-threshold-erdos-gyarfas/) · [Version 1.0](https://github.com/GhoulRabbit/linear-threshold-erdos-gyarfas/tree/v1.0) · [Citation](CITATION.cff)

Does the generalized Ramsey number at the linear threshold, divided by n, converge for every clique order p? At q = s binom(p,2) − p + 3, the limit of f_s(n,p,q)/n is the infimum of f_s(m,p,q)/(m−1) over all m ≥ p. We determine it for every s and 3 ≤ p ≤ 7. At p = 6 it is irrational for every s ≥ 3. At p = 7 and s = 1 almost every edge of any near-optimal coloring belongs to a group with a specified 133-edge pattern.

完全图的边各取 s 种颜色，每个 p 点团至少用 s·C(p,2)−p+3 种颜色时，所需最少总色数与顶点数之比有极限。p 从 3 到 7、任意 s 的系数均已确定。单色标号时六点为 5/6，七点为 121/133。六点且 s 至少为 3 时系数为无理数。

Zirun Nie. The linear threshold in the Erdős–Gyárfás problem. Preprint, version 1.0, 27 December 2026. https://github.com/GhoulRabbit/linear-threshold-erdos-gyarfas/tree/v1.0
