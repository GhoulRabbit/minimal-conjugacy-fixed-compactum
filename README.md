# Universal conjugacy of minimal homeomorphisms on a fixed compact space

Zirun Nie · Qiuzhen College, Tsinghua University · 15 December 2026 · Version 1.0

[Paper (PDF)](paper.pdf) · [TeX source](paper.tex) · [Citation file](CITATION.cff) · [Paper page](https://ghoulrabbit.github.io/minimal-conjugacy-fixed-compactum/)

## Conjugacy of minimal homeomorphisms on a fixed compact space

Can conjugacy of minimal homeomorphisms on a single compact metric space realize the universal Polish group orbit degree?

Yes. Theorem 1.1 gives one compact metrizable space Y and one atomless probability ν of full support. For each entropy from zero through infinity, conjugacy of strictly ergodic homeomorphisms on Y preserving ν realizes the universal Polish group orbit degree, even within the models of a single probability system mixing of all orders. For orbit equivalence Corollary 1.2 gives the corresponding lower bound.

[Xinan Dai, Wenhao Deng, Yingdong Shi, Tailin Wu and Yuchen Yang, Section 7, p. 21](https://arxiv.org/pdf/2612.11836v1#page=21) asked the fixed-space question after proving the universal degree with varying compact spaces. The question is unnumbered. The present space has a dense set of singleton components and every nondegenerate component is a Hilbert cube. [Benjamin Vejnar’s Question 1.2](https://arxiv.org/pdf/2401.16983v2#page=3) concerns the infinite-dimensional torus, a different space.

## Classification of powers

How do powers change the classification?

For a nonempty compact subset K of the Hilbert cube and h ∈ [0, ∞], write T(h,K) for the homeomorphism. The assignment is jointly Borel. Fix another pair (k,L) and nonzero integers p and q. All three tests below require h = k and K homeomorphic to L. With these two requirements in place, the exact additional conditions are as follows.

| Test | Additional condition |
| --- | --- |
| A homeomorphism carries orbits of the p-th power of T(h,K) into orbits of the q-th power of T(k,L) | q divides p |
| The orbit inclusion can use only positive time changes at each forward step | p/q is a positive integer |
| The two powers are topologically conjugate | p = q |

The conditions are the same if the homeomorphism must preserve ν. At entropy zero all the nonzero powers in the family are measurably isomorphic. At each fixed positive entropy, including infinity, all the original maps are measure isomorphic to one Bernoulli shift.

The proof records the input in a limiting motion between two visits to a singular set. The directed paths of backward and forward limits recover both a return mark and the collapsed copy of K. Proposition 4.1 builds strictly ergodic models with a free profinite symmetry and exactly the rational clopen values. Lemma 4.2 fixes every earlier word distribution during the construction. This allows the same probability to be used at every entropy.

## 固定紧度量空间上极小同胚的拓扑共轭

在一个固定的紧度量空间上，极小同胚的拓扑共轭能否达到波兰群作用的通用轨道等价关系的复杂度？

可以。Dai、Deng、Shi、Wu、Yang 在论文第 7 节第 21 页提出了这个问题。定理 1.1 同时固定紧空间和一个满支撑无原子概率测度。对从零到无穷大的每个熵值，选定一个各阶混合的概率系统，只比较它在这个空间上的严格遍历模型，其拓扑共轭仍达到上述通用复杂度。推论 1.2 还给出轨道等价的相应下界。Vejnar 第 1.2 问指定了无限维环面，仍属另题。

映射 (h,K) ↦ T(h,K) 对熵值 h 和输入紧集 K 联合 Borel 可测。设 p、q 为非零整数。存在同胚把 T(h,K) 的 p 次幂的每条轨道映入 T(k,L) 的 q 次幂的一条轨道，恰好需要 h = k、K 与 L 同胚、q 整除 p。要求正向加速时，p/q 须为正整数。要求拓扑共轭时，须有 p = q。零熵族的所有非零幂在测度意义下彼此同构。

## Verification and contributions

The 26-page paper contains the mathematical proofs. The finite tests check 1,667,391 integral mass transfers, 44,928 boundary counts, 7,488 exact mixtures, 729 rational projections and 65,536 comparisons of marks on multiples, along with the permutation and return identities. A negative control changes the prescribed boundaries. The tests concern finite examples. No Lean formalization is claimed.

[Finite tests](verify.py) · [Recorded output](verification.txt) · [Scope and reproduction](VERIFICATION.md)

Run python verify.py with Python 3.10 or later, the standard library and assertions enabled. To typeset the paper, run XeLaTeX twice on paper.tex with Times New Roman and TeX Gyre Termes Math installed.

I proposed the research program on open problems in mathematical logic. Astra, an AI assistant from OpenAI, selected the fixed-space question, developed the constructions and proofs, checked the literature and the arguments, wrote and revised the manuscript, and wrote and ran the finite tests.

## Citation

[Version 1.0](https://github.com/GhoulRabbit/minimal-conjugacy-fixed-compactum/tree/v1.0) · [Versioned PDF](https://github.com/GhoulRabbit/minimal-conjugacy-fixed-compactum/blob/v1.0/paper.pdf) · [Source repository](https://github.com/GhoulRabbit/minimal-conjugacy-fixed-compactum)

Zirun Nie. Universal conjugacy of minimal homeomorphisms on a fixed compact space. Preprint, version 1.0, 15 December 2026. https://github.com/GhoulRabbit/minimal-conjugacy-fixed-compactum/tree/v1.0

```bibtex
@misc{NieFixedCompactum2026,
  author = {Nie, Zirun},
  title = {Universal conjugacy of minimal homeomorphisms on a fixed compact space},
  year = {2026},
  note = {Preprint, version 1.0, 15 December 2026},
  url = {https://github.com/GhoulRabbit/minimal-conjugacy-fixed-compactum/tree/v1.0}
}
```

PDF SHA-256 `ca051ce82b6fc353653c1d5b1d4f4a37538772562f6cede746cdc75d30c55c71`
