"""One-shot verification on a flagged binary record. Bit 0 denotes the first site."""


def accepts(n, checks, record, erased, budget):
    """Return whether the visible bits extend to a word satisfying every check.

    Each check is an n-bit integer specifying a parity that must be even.
    An erased position has a one in the mask. Its value in record is ignored.
    """
    if n < 1 or not 0 <= budget <= n:
        raise ValueError("require n >= 1 and 0 <= budget <= n")
    checks = tuple(checks)
    if any(x < 0 or x.bit_length() > n for x in (record, erased, *checks)):
        raise ValueError("each input word must fit into n bits")
    if erased.bit_count() > budget:
        return False

    # Unknowns are exactly the erased bits. Store independent equations
    # by their highest remaining unknown, with the right-hand bit separate.
    visible = record & ~erased
    pivots = {}
    for row in checks:
        left = row & erased
        right = (row & visible).bit_count() % 2
        while left:
            pivot = left.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = left, right
                break
            old_left, old_right = pivots[pivot]
            left ^= old_left
            right ^= old_right
        else:
            if right:  # A reduced row says 0 = 1.
                return False
    return True
