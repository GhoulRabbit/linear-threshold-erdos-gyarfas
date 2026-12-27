# The linear threshold in the Erdős–Gyárfás problem

Zirun Nie · Qiuzhen College, Tsinghua University · Version 2.0, 27 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/linear-threshold-erdos-gyarfas/) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS)

At the linear threshold in the Erdős–Gyárfás problem, the limiting coefficient equals s exactly when p = 3 or when p is odd and s ≥ 2. Ordinary colorings have coefficient strictly below one for every p ≥ 4.

Give each edge of the complete graph on n vertices a set of s colors. Require every p vertices to see at least s·C(p,2) − p + 3 distinct colors on their edges. Write L(n) for the minimum number of colors used in the graph and λ for the limit of L(n)/n.

## Equality in the upper bound at the linear threshold

Chen, Fan and Wang give bounds for set-colorings in [Theorem 1.5](https://arxiv.org/pdf/2612.01688v1#page=4). For p ≥ 5, their lower and upper bounds on λ are s − (p − 3)/(4p − 10) and s. For p = 4 they determined the exact value s − 1/6. Version 2.0 settles the sharpness question for every pair p ≥ 3, s ≥ 1.

For odd p ≥ 5 and s ≥ 2, Theorem 1.2 gives L(n) ≥ s(n − 1) for every n ≥ p. Equality requires every color class to be a perfect matching. Within every a vertices, 3 ≤ a ≤ p, at most a − 3 color occurrences may repeat, counting each occurrence after the first.

For every even p ≥ 4 the construction uses fewer than s colors per vertex in the limit. For ordinary edge colorings (s = 1), the strict bound also holds at every odd p ≥ 5. Starting from four vertices, we attach a triangle for a missing vertex–color pair of minimum supporting order. Any resulting mixed tight set gains two vertices over its old part. Its even order excludes equality with the forbidden odd order p.

## The limit at the linear threshold

Does the generalized Ramsey number at the linear threshold, divided by n, converge for every clique order p? Bennett, Cushman and Dudek posed this question for ordinary colorings in [Conjecture 21](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i1p16/pdf/#page=16) ([Conjecture 1 in the preprint](https://arxiv.org/pdf/2309.00182v2#page=13)).

Theorem 1.1 proves convergence for every p ≥ 3 and s ≥ 1, with λ equal to the infimum of L(m)/(m − 1) over m ≥ p. The paper determines λ for all s at orders 3 through 7. In particular the ordinary coefficients for f(n,6,12) and f(n,7,17) are 5/6 and 121/133.

## Verification

The [verification notes](VERIFICATION.md) cover the [six-vertex](check.py) and [seven-vertex](check_seven.py) calculations with their [output](checks.txt), and the [parity checks](check_parity.py) with their [output](parity-checks.txt). The proofs are in the paper. Compile the source with XeLaTeX using Times New Roman and TeX Gyre Termes Math.

## Versions and citation

[Version 1.0](https://github.com/GhoulRabbit/linear-threshold-erdos-gyarfas/tree/v1.0) contains the limit theorem and the coefficients through order seven. [Version 2.0](https://github.com/GhoulRabbit/linear-threshold-erdos-gyarfas/tree/v2.0) classifies all cases of equality in the upper coefficient, gives the finite equality restrictions and proves strict improvement for ordinary colorings at every order at least four. Both versions are dated 27 December 2026.

Zirun Nie. The linear threshold in the Erdős–Gyárfás problem. Preprint, version 2.0, 27 December 2026. https://github.com/GhoulRabbit/linear-threshold-erdos-gyarfas/tree/v2.0

## 中文摘要

给完全图的每条边标上 s 种不同的颜色，要求每个 p 点团合计至少出现 s·C(p,2)−p+3 种颜色。总色数的最小值除以顶点数有极限。对所有 p ≥ 3 和 s ≥ 1，这个极限恰在 p = 3 或者 p 为奇数且 s ≥ 2 时等于 s，其余情况均严格小于 s。特别地，每条边只标一种颜色时，所有 p ≥ 4 的极限都严格小于 1。

## Acknowledgment

I asked for substantial open problems where a method developed for one question could resolve another, and for the strongest general results supported by the argument. This led to the use of sparsity and random constructions from the Brown–Erdős–Sós problem at the linear coloring threshold, including the set-coloring extension. Astra, an AI assistant from OpenAI, identified the conjecture and the recent work on set-colorings, developed the constructions and proofs, checked the sources and finite examples, and drafted this paper. I asked that earlier results be strengthened by returning to their open cases. In this revision Astra developed the argument with reserved vertices and the iterative constructions in Sections 11 and 12.
