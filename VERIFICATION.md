# Reproduction and verification

The paper is a standalone XeLaTeX source. The diagram is drawn in TikZ.
Use Times New Roman and TeX Gyre Termes Math. The checks require Python
3.10 or newer, with assertions enabled and no additional modules.

~~~sh
xelatex -interaction=nonstopmode -halt-on-error paper.tex
xelatex -interaction=nonstopmode -halt-on-error paper.tex
python check.py
python check_seven.py
python check_parity.py
~~~

[Expected output](checks.txt) records one run with the two file names
as separators. The proofs are mathematical. The scripts exercise the
local inequalities and finite constructions independently of the
asymptotic arguments. No proof assistant was used.

## Six vertices

The first script enumerates the partitions of the color positions on
a four-vertex clique with at most two repetitions for widths 1 through 4.
It filters out repeated entries within an edge and checks the missing
incidences of adjacent repeated triangles. In the ordinary six-vertex case
it examines 111,126 equality patterns of the 15 edge labels with at most
three repetitions. Of those, 108,556 satisfy the additional sparsity
conditions. It checks the selected components and unused-pair bounds
there. The threshold allows nonsparse colorings with large palettes.

For widths 1 through 3, the script also joins two triangles at a missing
incidence, two such pairs of triangles at a missing graph edge, and
two filled systems at an incidence first seen on five vertices.
It inspects induced vertex subsets up to size six after each step.
For width 3 it builds 121 affine blocks over the field of order 11
and greedily finds 52 extra labels. It tests all choices of two
components and all triples of edges. This example checks the
construction at one field size. The large-order existence argument
is in Lemma 6.1.

## Seven vertices

The second script enumerates all 35,995,730 equality patterns on
the 21 edges with up to four repetitions, with colors anonymous.
It uses representatives under vertex permutations, retaining the
stabilizer after each nontrivial color class. Classes of equal size
are ordered during this search. Orbit sizes are summed and the
corresponding factorials divided out. The weighted totals are
cross-checked against direct counts for every list of class sizes.
For sparse representatives it checks the multiplicity of missing
pairs, the disjointness of private pairs, and the amounts available
at extendible and nonextendible four-sets.

For the construction it glues two 13-edge graphs along one of the
eight indicated gaps. It checks all subsets of the 18 original
vertices of size at most seven. Filling 15 distinct gaps leaves
40 missing incidences for the 80 new triangles. The program then
checks 5,755,385 choices of old vertices and complete new leaf pairs.
A lone new leaf creates no repetition, so omitting it preserves any
violation. The final graph has 281 edges, 514 vertex–color pairs
and 128 color pairs in the supports through order four. This small
example tests the local mechanism. The negligible ratio of filling
edges to original copies is obtained by the alteration lemma.
The final arithmetic check tests a multiplicity estimate used in
version 1.0, Proposition 8.2, at 22,650 boundary instances.
The uniform odd-order proof in version 2.0 supersedes that proposition.

## Version 2.0 and the parity criterion

[Version 1.0](https://github.com/GhoulRabbit/linear-threshold-erdos-gyarfas/tree/5cdc07f08e4b6365cf73a92b8b5dc5d7c8612cfe)
already proves convergence, the values through seven vertices
and two further ranges at odd orders. The two earlier programs
and their recorded output have been retained and checked by rerunning.
The new [parity checks](check_parity.py) have separate
[recorded output](parity-checks.txt).

The new program enumerates every nonempty edge subset of the
triangular and four-vertex seeds, and a five-vertex comparison.
It tests triangle labels of sizes 1, 2, 3, 10 and 50. It checks
the tight orders and the strict saving in the vertex–color count
at the specified cutoff. The attachment check examines every
eligible pair of the four-vertex seed and every nonempty fragment
after the attachment, both before and after completion.
The program also checks the reserve
inequalities for label sizes 2 through 100 and clique orders 3 through
500, and the step sizes for odd orders 5 through 299. The general
growth and packing arguments are proved in the paper.

[Chen, Fan and Wang, Theorem 1.5, page 4](https://arxiv.org/pdf/2612.01688v1#page=4)
give the coefficient s−1/6 at order four, and for p≥5 the general
interval from s−(p−3)/(4p−10) to s. Version 2.0 determines exactly
when the upper endpoint is attained for every s≥1. For s=1
it proves strict improvement for every p≥4.
Searches on 27 December 2026 for the authors, arXiv identifier,
linear threshold, parity, set-coloring and generalized Ramsey
coefficients, including GitHub repository names, descriptions and
READMEs, found no earlier result with this classification.

## Source checks, 27 December 2026 in Beijing

The linear limit problem is Conjecture 21 of
[Bennett, Cushman and Dudek, published version](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i1p16/pdf/)
and Conjecture 1 of [the second preprint](https://arxiv.org/abs/2309.00182v2).
Their Conjecture 22 concerns quadratic growth and is separate.
For the preceding small orders see the
[four-vertex paper](https://arxiv.org/abs/2207.02920)
and the [five-vertex paper](https://doi.org/10.1002/jgt.70015).
Their general threshold bounds use the
[(6,4) density](https://pikhurko.github.io/E/GlockJoosKimKuhnLichevPikhurko24pams.pdf)
and the [(7,5) density, including equation (1.3)](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/on-the-k-text2-kproblem-of-brown-erdos-and-sos-for-k-567/7E8DA3A9D3E58398A00D991F7830D14A).
The set-coloring thresholds are those of
[Chen, Fan and Wang, Corollary 1.2](https://arxiv.org/abs/2612.01688v1).

The matching input is [Joos, Mubayi and Smith, version 2](https://arxiv.org/abs/2407.18144v2),
Theorems 3.1 and 4.1. The distinction of the two prescribed graph
edges in (D4) follows the application in Appendix A.1.4 and the
summation in (5.7). The outside incidence forest adapts
[Delcourt and Postle, Lemma 2.2](https://arxiv.org/abs/2210.01105v2).
The finite sharing construction adapts the correlated selection in
[Chao, Huang and Liu, Lemma 3.8 and Facts 3.15–3.18](https://arxiv.org/abs/2609.38115v1)
to vertices and colors.

Searches of the arXiv listings, indexed articles, Hexagon and GitHub
repository names, descriptions, READMEs and issues used the authors,
the two conjecture numbers and arXiv identifiers, the linear threshold,
the six- and seven-vertex parameters, and the proposed coefficients.
No earlier proof of the general linear limit or matching solution at
six or seven vertices turned up in the material checked. The searches
are limited by indexing and do not establish priority.
