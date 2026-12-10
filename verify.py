"""Exact integer and rational checks for the block-sum formula, Python 3."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

S = {0, 1, 4, 9, 16, 25}


def support_table():
    parts = [p for k in range(1, len(S)+1) for p in combinations(sorted(S), k)]
    out = Counter()
    for A, B in product(parts, repeat=2):
        # Images of the first element of A determine each candidate parameter.
        alpha = sum(all(a+d in S for a in A) and all(b-d in S for b in B)
                    for d in (v-A[0] for v in S))
        beta = sum(all(c-a in S for a in A) and all(26-c-b in S for b in B)
                   for c in (v+A[0] for v in S))
        if beta:
            out[len(A), len(B), alpha, beta] += 1
    return out


def coefficients():
    even, odd = Counter(), Counter()
    tab = support_table()
    for (r, s, a, b), mult in sorted(tab.items()):
        print((r, s, a, b), mult)
        for i in range(1, r+1):
            for j in range(1, s+1):
                weight = mult * (-1)**(r+s-i-j) * comb(r, i) * comb(s, j)
                base = i*j*a*b
                even[base] += Fraction(weight, a)
                odd[base] += weight*i
    assert all(int(v) == v for v in even.values())
    return [{d: int(v) for d, v in tab.items() if v} for tab in (even, odd)]


def direct(n):
    """Build the adjacency graph of compatible rows by the local rule alone."""
    rows = list(product(S, repeat=n))
    successors = {}
    for row in rows:
        dest = []
        for start in S:
            nxt = [start]
            for x, y in zip(row, row[1:]):
                item = 26 - x - y - nxt[-1]
                if item not in S:
                    break
                nxt.append(item)
            else:
                dest.append(tuple(nxt))
        if dest:
            successors[row] = dest
    counts = {r: 1 for r in successors}
    for _ in range(n-1):
        counts = {r: sum(counts[p] for p in ps) for r, ps in successors.items()}
    return sum(counts.values())


def main():
    even, odd = coefficients()
    assert even == {1: -6, 2: -28, 4: 18, 8: 4}
    assert odd == {1: -6, 2: -42, 4: 38, 8: 12}
    for n in range(2, 7):
        value = sum(w*d**(n//2) for d, w in (odd if n % 2 else even).items())
        assert direct(n) == value
        print("n =", n, "count =", value)
    print("Coefficient identities and direct row counts agree.")


if __name__ == "__main__":
    main()
