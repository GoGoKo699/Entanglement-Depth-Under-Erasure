"""Deterministic finite checks. Run with python3 verification/check.py."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod

from completion import accepts


def span(rows):
    words = [0]
    for row in rows:
        words += [word ^ row for word in words]
    return words


def parity(x):
    return x.bit_count() % 2


def check_completion(n, words, checks):
    """Compare elimination with literal extension for every record and mask."""
    masks = range(1 << n)
    for record in range(1 << n):
        minimum = n + 1
        for mask in masks:
            possible = any((record ^ word) & ~mask == 0 for word in words)
            weight = mask.bit_count()
            assert accepts(n, checks, record, mask, weight) == possible
            if weight:
                assert not accepts(n, checks, record, mask, weight - 1)
            if possible:
                minimum = min(minimum, weight)
        assert minimum == min((record ^ word).bit_count() for word in words)


def check_spectra(n, words, dual):
    """Direct partial trace of the uniform superposition for every proper cut."""
    for a in range(1, (1 << n) - 1):
        # The unnormalized reduced state R has trace equal to the code size.
        r = Counter((x & a, y & a) for x, y in product(words, repeat=2)
                    if (x ^ y) & ~a == 0)
        labels = {x & a for x in words}
        assert sum(r[i, i] for i in labels) == len(words)
        short = sum(x & ~a == 0 for x in words)
        short_dual = sum(x & ~a == 0 for x in dual)
        rank = Fraction(1 << a.bit_count(), short * short_dual)
        assert rank.denominator == 1
        for i, j in product(labels, repeat=2):
            entry = sum(r[i, k] * r[k, j] for k in labels)
            assert rank * entry == len(words) * r[i, j]


def check_seven_sites():
    # The nonzero three-bit columns give the simplex code. Form its dual
    # from the definition and use all valid parity checks, including redundant ones.
    n = 7
    rows = [sum(1 << (j - 1) for j in range(1, 8) if j & (1 << k))
            for k in range(3)]
    code = span(rows)
    dual = [x for x in range(1 << n) if not any(parity(x & g) for g in rows)]
    assert len(set(code)) == 8 and len(dual) == 16
    for words, checks in ((code, dual), (dual, code)):
        check_completion(n, words, checks)
        check_spectra(n, words, checks)
    print("Seven sites: 32768 record-mask pairs and 252 reduced states passed.")


def check_sectors():
    # Binary Golay generator extended by parity. Check its needed properties.
    octad = [0, 1, 5, 6, 7, 9, 11, 23]
    g = sum(1 << i for i in octad[:-1])
    rows = [(g << i) | (1 << 23) for i in range(12)]
    code = span(rows)
    assert len(set(code)) == 4096
    assert all(parity(x & y) == 0 for x, y in product(rows, repeat=2))
    assert min(x.bit_count() for x in code if x) == 8

    # L = 1. Project the code onto B and also shorten it to B.
    # Distinct X corrections should give disjoint supports. Distinct Z
    # corrections should give orthogonal phase patterns on each coset.
    for m in (5, 6):
        a = sum(1 << i for i in octad[:m])
        projection = {x & ~a for x in code}
        short = [x for x in code if not (x & a)]
        assert len(projection) == len(code) and len(short) == 2 ** (12 - m)
        errors = [0] + [1 << i for i in range(24) if not ((1 << i) & a)]
        collisions = []
        for u, v in combinations(errors, 2):
            shared_support = (u ^ v) in projection
            overlap = sum((-1) ** parity(x & (u ^ v)) for x in short)
            assert shared_support == (overlap != 0)
            if shared_support:
                collisions.append((u.bit_length(), v.bit_length()))
        if m == 5:
            assert len(errors) == 20 and not collisions
        else:
            # The two remaining octad positions differ by a projected word.
            assert collisions == [(12, 24)]
    print("Golay: 400 orthogonal B sectors at m=5. Sites 12 and 24 collide at m=6.")


def pair_outcomes(m, phases, transpose):
    """Trace the density matrix against every tensor product of binary effects."""
    # The input amplitude on (a,b) is i**phases[a,b] / sqrt(len(phases)).
    # Both projectors are real, so only the real part of the density contributes.
    ket = (0, 1, -1, 0) if transpose else (1, 0, 0, 1)  # singlet or Phi+
    law = [0] * (1 << m)
    for (a, b), (c, d) in product(phases, repeat=2):
        real = (1, 0, -1, 0)[(phases[a, b] - phases[c, d]) % 4]
        if transpose:
            b, d = d, b  # partial transpose on B
        entries = []
        for j in range(m):
            row = 2 * ((a >> j) & 1) + ((b >> j) & 1)
            col = 2 * ((c >> j) & 1) + ((d >> j) & 1)
            yes = ket[row] * ket[col]
            entries.append((2 * (row == col) - yes, yes))  # twice (I-P, P)
        for mask in range(1 << m):
            law[mask] += real * prod(e[(mask >> j) & 1] for j, e in enumerate(entries))
    assert min(law) >= 0 and sum(law) == len(phases) * (1 << m)
    return [Fraction(value, sum(law)) for value in law]


def check_polynomial():
    # Each side is a sparse local state, with phases in quarter turns.
    bell = {0: 0, 3: 0}
    examples = [(1, {0: 0, 1: 1}, {0: 0, 1: 1}),
                (2, bell, bell),
                (3, {0: 0, 3: 1, 5: 3}, {1: 0, 3: 1, 7: 0})]
    for m, a, b in examples:
        phases = {(i, j): a[i] + b[j] for i in a for j in b}
        h = pair_outcomes(m, phases, False)
        r = pair_outcomes(m, phases, True)
        direct = [sum(p for mask, p in enumerate(h) if mask.bit_count() == k)
                  for k in range(m + 1)]
        transformed = [0] * (m + 1)
        for mask, p in enumerate(r):
            # Expand the signed polynomial (1+z)^(m-j) (3-z)^j / 2^m.
            j = mask.bit_count()
            for u, v in product(range(m - j + 1), range(j + 1)):
                coeff = comb(m - j, u) * comb(j, v) * 3 ** (j - v) * (-1) ** v
                transformed[u + v] += p * coeff / (1 << m)
        assert direct == transformed
        if m == 1:
            assert h[1] == 0 and r[1] == Fraction(1, 2)
        if m == 2:
            assert h == [Fraction(3, 4), 0, 0, Fraction(1, 4)]
    print("Bell count: polynomial coefficients agree for 1, 2 and 3 pairs.")


def vector(axis, bit):
    """Unnormalized real eigenvector for a chosen local outcome."""
    a, b = axis
    return (-b, a) if bit else (a, b)


def norm2(axis):
    a, b = axis
    return a * a + b * b


def ghz(axes):
    """Product-basis Born probabilities for (|0...0> + |1...1>)/sqrt(2)."""
    denominator = 2 * prod(map(norm2, axes))
    law = {}
    for x in range(1 << len(axes)):
        vectors = [vector(axis, (x >> i) & 1) for i, axis in enumerate(axes)]
        amplitude = prod(a for a, b in vectors) + prod(b for a, b in vectors)
        law[x] = Fraction(amplitude ** 2, denominator)
    assert sum(law.values()) == 1
    return law


def dephased_law(axes, s):
    """Enumerate measurement and repreparation, without using a flip model."""
    out = Counter()
    for choices in product(((1, 0), (1, 1)), repeat=s):  # Z or X
        pre = ghz(choices + axes[s:])
        for x, p in pre.items():
            untouched = x & ~((1 << s) - 1)
            for y in range(1 << s):
                probability = p / (1 << s)
                for i in range(s):
                    a, b = vector(choices[i], (x >> i) & 1)
                    c, d = vector(axes[i], (y >> i) & 1)
                    overlap = (a * c + b * d) ** 2
                    norms = norm2(choices[i]) * norm2(axes[i])
                    probability *= Fraction(overlap, norms)
                out[untouched | y] += probability
    assert sum(out.values()) == 1
    return out


def flagged(law, kernel):
    """Apply a mask channel using only this side's setting-specific record."""
    out = Counter()
    for x, p in law.items():
        if not p:
            continue
        assert sum(kernel[x].values()) == 1
        for mask, probability in kernel[x].items():
            out[mask, x & ~mask] += p * probability
    assert sum(out.values()) == 1
    return out


def check_coupling():
    s, budget = 3, 1
    settings = (((2, 1), (3, 1), (1, 2), (4, 1), (3, 2), (5, 2)),
                ((3, 1), (2, 3), (1, 3), (2, 1), (2, 3), (3, 2)))
    for u, v in zip(*settings):
        # Distinct local Bloch directions that are neither parallel nor orthogonal.
        overlap = (u[0] * v[0] + u[1] * v[1]) ** 2
        norms = norm2(u) * norm2(v)
        assert 0 < overlap < norms and 2 * overlap != norms
    tail = sum(Fraction(comb(s, k) * 3 ** (s - k), 4 ** s)
               for k in range(budget + 1, s + 1))
    for axes in settings:
        ideal = ghz(axes)
        shallow = dephased_law(axes, s)
        # On overflow erase nothing. Otherwise hide exactly the differences.
        from_ideal = {x: Counter() for x in ideal}
        from_shallow = {y: Counter() for y in shallow}
        flip_law = Counter()
        for x, p in ideal.items():
            for error in range(1 << s):
                q = Fraction(3 ** (s - error.bit_count()), 4 ** s)
                y = x ^ error
                mask = error if error.bit_count() <= budget else 0
                flip_law[y] += p * q
                from_ideal[x][mask] += q
                if shallow[y]:
                    from_shallow[y][mask] += p * q / shallow[y]
        assert flip_law == shallow
        left = flagged(ideal, from_ideal)
        right = flagged(shallow, from_shallow)
        keys = left.keys() | right.keys()
        tv = sum(abs(left[k] - right[k]) for k in keys) / 2
        assert all(left[k] == right[k] for k in keys if k[0])
        assert 0 < tv <= tail
        print(f"Flagged GHZ: TV = {tv}, bounded by {tail}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all assertions are enabled.")
    check_seven_sites()
    check_sectors()
    check_polynomial()
    check_coupling()
