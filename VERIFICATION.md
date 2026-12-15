# Verification and reproduction

Version 1.0 · 15 December 2026

The mathematical arguments are in [the paper](paper.pdf). The [test program](verify.py) uses Python 3.10 or later and the standard library. Run the following from the repository root with assertions enabled.

~~~text
python verify.py
~~~

The [recorded output](verification.txt) is from Python 3.12.14. All comparisons use integers, exact rational arithmetic or finite sets. The tests cover finite identities and sample configurations. The topological, ergodic, limiting and Borel arguments have written proofs. There is no Lean certificate.

## What the finite checks cover

- **Lemma 2.1.** The program tests 1,667,391 pairs of integer mass vectors of equal total at most six on increasing rooted trees of at most five vertices. The reserve at each vertex is 61. The signed subtree transfers fit on both sides and leave equal residual amounts.
- **Lemmas 3.1 and 3.2.** The checks evaluate the radial formula on rational samples and verify the directed paths for subdivision indices from 1 through 20. The letter and permutation identities include a noncommutative product of two symmetric groups on three letters. The extension theorem and the matching argument for general compacta are used in the paper.
- **Proposition 4.1 and Lemma 4.2.** The tests examine 573 maximal separated sets and 44,928 comparisons of cyclic counts with counts assigned to a column and the fixed beginning of its successor. They check 7,488 mixtures with proportions 1/2, 1/3 and 1/6. A negative control shows how a pair count changes when prefixes can move. A separate calculation corrects the projected distribution in 729 stationary binary pair examples and checks the strict positivity of the barycentric weights.
- **Lemma 4.3 and Section 6.** The return times are illustrative integers of the prescribed residues. The checks test signed changes of visit indices, divisibility, integer powers and signs. They also compare 65,536 pairs of six-bit words with the tags restricted to multiples of each of 16 integers. The infinite return sequences are constructed in the proof.
- **Supplementary cases.** The last seven lines of the output after the heading retain checks for alternative constructions by nested cuts, trimmed words and repeated translated words. They are separate from the fixed-boundary argument in the proof of Lemma 4.2.

## Logical checks in the manuscript

The input compactum can be all of the Hilbert cube. Even then the collapsed set lies in a null face. The transverse polygon keeps a common interior point at collapse. Reversing the limiting motion reverses both end arrows of every path. This distinguishes the sign of the target time.

For the interpolation step, a target vector in the relative interior has an interior lift because projection of the full extension polytope is onto. Splitting the base cuts by type preserves every column length and both boundary words. The count of starts includes all starts crossing the next cut. The resulting law is the exact weighted combination, so a rational point can be chosen while retaining the old distribution. Later projections preserve it. The uniform estimate is applied directly to the projected word probabilities. The fixed initial group coordinate has uniform finite projections and therefore supplies all rational clopen values.

In the return argument the two visible indices in the target are initially allowed to differ. The two limits have the same base point, and aperiodicity forces equality of the indices. This removes an additive error before using the integer residue test. All multiples of the source exponent are used to recover the entropy bits. The absolute value of the source exponent itself suffices for the divisibility test.

For the joint Borel choice, the compact graph closure is the support of the lifted probability. The transporters of the measured compacta are nonempty closed cosets of one fixed stabilizer. Both the hitting set of an open set and its complement are analytic. The Borel selection step uses this observation after the intrinsic probabilities have been matched.

## Typesetting

Install XeLaTeX, Times New Roman and TeX Gyre Termes Math. In the repository root, run the following twice.

~~~text
xelatex -interaction=nonstopmode -halt-on-error paper.tex
~~~

The 26-page A4 PDF uses embedded Times New Roman and TeX Gyre Termes Math. The body uses 12-point type on a 19-point baseline with 6 points of paragraph space. Rebuilding may change PDF metadata and font subset names. Compare the text and mathematical layout across builds.
