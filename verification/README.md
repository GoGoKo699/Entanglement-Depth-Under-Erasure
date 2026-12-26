# Checking an incomplete measurement

Run the deterministic checks from the repository root with Python 3.10 or later. Only the standard library is required.

```sh
python3 verification/check.py
```

## Test a single record

[completion.py](completion.py) tests whether the visible bits extend to a legal word. Supply parity checks spanning the dual of the allowed outcome code. For a uniform superposition over C, use rows spanning C⊥ for the Z setting and rows spanning C for the X setting. A row specifies sites whose bits must sum to zero modulo two.

Each integer encodes one bit per site, starting at the least significant bit. A one in the erasure mask hides that site regardless of the bit stored in the record. The test rejects an over-budget mask. Otherwise it solves the remaining parity equations by binary elimination, without searching over masks or completing every possible string.

For example, suppose the only legal words are 000 and 111. Run the following from this directory.

```python
from completion import accepts

checks = (0b011, 0b110)
assert accepts(3, checks, 0b101, 0b010, 1)      # 1?1 extends to 111
assert not accepts(3, checks, 0b100, 0b010, 1)  # 1?0 has no extension
```

## What the checks establish

[check.py](check.py) uses exact integer and rational arithmetic.

| Check | Reference calculation | Result |
| --- | --- | --- |
| Mask feasibility | Enumerate all legal completions for the seven-site simplex code and its dual. Compare the least number of erasures with Hamming distance. | All 32,768 combinations of setting, record and mask agree. |
| Schmidt spectrum | Form each reduced state by partial trace and verify that its square is the state divided by the predicted rank. | All 252 reduced states have the predicted flat nonzero spectrum. |
| Local error sectors | On the extended binary Golay code of distance eight, allow one error per basis. Compare translated supports and phase overlaps on the larger side of the cut. | Five sites of one weight-eight word give 400 orthogonal sectors. At six sites the strict distance condition becomes equality, and corrections on sites 12 and 24 coincide in syndrome. |
| Bell count polynomial | Compute Φ+ outcomes directly on the state and singlet outcomes after transposing side B. Expand the polynomial from the singlet law. | All coefficients agree on examples with one, two and three pairs, including complex amplitudes. |
| Full flagged law | On a six-qubit GHZ state, enumerate dephasing on three sites and both nonorthogonal product settings. Apply separate erasure rules conditioned on each side’s own record, hiding at most one discrepancy. | Independent flips with probability 1/4 reproduce the shallow law. Total variation including masks is 405963/3944000 and 6308893/70304000, each below the overflow probability 5/32. |

For the Bell count check, an outcome with r singlets on m pairs contributes the polynomial `(1+z)^(m−r) (3−z)^r / 2^m` weighted by its probability. Individual terms can have negative coefficients. Only the weighted sum gives the count law. In the two-pair case, A₁A₂ and B₁B₂ each hold a local Bell state. Each cross-cut pair succeeds with probability 1/4, and both succeed with probability 1/4. Independence would predict 1/16.

The examples isolate steps of the proof. They do not estimate the large-system threshold or the behavior at its boundary.
