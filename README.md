# Counting square-valued arrays with local sum 26

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A159226](https://oeis.org/A159226) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　どの2×2部分も和が26となる平方数配列の個数を、偶数辺・奇数辺それぞれで明示。

Let $N_n$ count $n\times n$ arrays of nonnegative perfect squares such that every contiguous $2\times2$ block sums to 26. Entries are square values, with no choice of sign, and $n\ge2$. The following formulas prove the empirical evaluation proposed by Václav Kotěšovec for [OEIS A159226](https://oeis.org/A159226).

**Theorem.** For all $m\ge1$,

$$
N_{2m}=4\cdot 8^m+18\cdot 4^m-28\cdot 2^m-6,
$$

$$
N_{2m+1}=12\cdot 8^m+38\cdot 4^m-42\cdot 2^m-6.
$$

## The first row determines the available rows

Every entry belongs to $S=\{0,1,4,9,16,25\}$ because it is part of a block. Fix a first row $u$ and let $h_j=u_j+u_{j+1}$. In an odd-numbered row the adjacent sums must be $h_j$, and in an even-numbered row they must be $26-h_j$. Conversely these requirements imply the block rule, so the remaining rows are independent once $u$ is fixed.

Write $A$ and $B$ for the sets of values occurring in the odd and even columns of $u$, respectively. Both are nonempty. Define

$$
\alpha=\#\{d\in\mathbb Z:A+d\subseteq S,\ B-d\subseteq S\},
$$

$$
\beta=\#\{c\in\mathbb Z:c-A\subseteq S,\ 26-c-B\subseteq S\}.
$$

In an odd row $v$, the differences $v_j-u_j$ alternate between $d$ and $-d$. In an even row the sums $v_j+u_j$ alternate between $c$ and $26-c$. Thus the counts of possible rows are exactly $\alpha$ and $\beta$, depending only on $A,B$. In particular $\alpha\ge1$.

For positive $p,r$ put

$$
H(p,r)=\sum_{i=1}^{r}(-1)^{r-i}\binom ri i^p.
$$

By inclusion-exclusion this counts words of length $p$ using every letter of a specified $r$-letter alphabet. With $p=\lceil n/2\rceil$, $q=\lfloor n/2\rfloor$, $r=|A|$ and $s=|B|$, we obtain

$$
N_n=\sum_{A,B} H(p,r)H(q,s)\alpha^{p-1}\beta^q.
$$

This counting argument also works for any finite alphabet of integers and fixed block sum, with the corresponding substitutions.

## Finite arithmetic certificate

For each ordered pair of nonempty subsets of $S$, choose $a=\min A$. The only possible values of $d$ are $t-a$ with $t\in S$. The only possible values of $c$ are $t+a$ with $t\in S$. Applying the two subset tests to these six candidates each gives the following table. Omit pairs with $\beta=0$, whose contribution vanishes. Swapping $A,B$ preserves both counts by $d\mapsto-d$ and $c\mapsto26-c$. For $r<s$, the multiplicities apply separately to either order.

| $(r,s)$ | $(\alpha,\beta)$ followed by its multiplicity |
|---|---|
| $(1,1)$ | $(1,1)\times2$, $(1,2)\times1$, $(2,1)\times2$, $(2,2)\times10$, $(2,4)\times2$, $(4,2)\times4$ |
| $(1,2)$ | $(1,1)\times19$, $(1,2)\times2$, $(2,1)\times4$ |
| $(1,3)$ | $(1,1)\times8$ |
| $(1,4)$ | $(1,1)\times2$ |
| $(2,2)$ | $(1,1)\times17$ |
| $(2,3)$ | $(1,1)\times4$ |
| $(2,4)$ | $(1,1)\times1$ |

Expand the two $H$ factors. For a table entry of multiplicity $M$ and indices $1\le i\le r$, $1\le j\le s$, set

$$
w=M(-1)^{r+s-i-j}\binom ri\binom sj,\qquad D=ij\alpha\beta.
$$

The resulting term is $(w/\alpha)D^m$ at $n=2m$ and $wiD^m$ at $n=2m+1$. Collecting equal bases gives

| Base $D$ | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| Even coefficient $E_D$ | −6 | −28 | 0 | 18 | 0 | 4 |
| Odd coefficient $O_D$ | −6 | −42 | 0 | 38 | 0 | 12 |

This proves both identities. Summing geometric series gives the empirical generating function in equivalent form,

$$
\sum_{n\ge2}N_n x^n
=\sum_{D\in\{1,2,4,8\}}(E_D+xO_D)\frac{Dx^2}{1-Dx^2}.
$$

## Verification and source status

Run `python3 -I -B verify.py`. The script checks all $63^2$ support pairs and both coefficient identities using exact rational arithmetic. A separate check constructs compatible rows directly from individual blocks for $2\le n\le6$, giving $42,158,426,1202,2970$.

R. H. Hardin introduced [A159226](https://oeis.org/A159226) on 6 April 2009. The [entry in internal format](https://oeis.org/A159226/internal) labels the evaluation and generating function of 30 November 2012 as empirical. Searches by identifier and local sum, including GitHub issues and Left to Solve pull requests on 10 December 2026, located no earlier proof of this particular evaluation. This note establishes the identity and makes no claim of priority.
