# What can a selective detector hide?

A verifier wants to certify entanglement depth greater than $`n-s`$. Imagine losing one result on a state with a perfectly predictable parity. If the detector sees the entire string, it can hide exactly the failures. Averaging the visible parities alone can then give a misleading answer.

## The experiment

A state is **k-producible** if it is a convex mixture of product states on blocks of size at most $`k`$. Both the partition and the block states can vary with the mixture component. The depth is the least such $`k`$.

The source supplies fresh, independent copies of a fixed state. The verifier knows the target and fixes a menu of two global settings. Each is a tensor product of single-qubit rank-one projective measurements. A setting is chosen after preparation, possibly using earlier reported records. The measurements themselves are trusted.

A detector sees the setting and all outcomes. It may replace up to $`L`$ bits by visible question marks, using coordinated randomness and past history. Every other bit must be correct. Every shot counts. This is loss of classical records after measurement. Physical loss before measurement, false signs and collective quantum measurements fall outside the model.

| Hypothesis | Error controlled uniformly over detectors |
| --- | --- |
| Specified target | Rejecting the target |
| Any $`(n-s)`$-producible state | Certifying depth above $`n-s`$ |

The two worst cases may use different erasure rules. For a fixed error tolerance $`0\lt\epsilon\lt1/2`$, require both errors at most $`\epsilon`$. The question is whether some family of targets and tests can do this with a copy budget bounded independently of system size.

## Bounded-copy theorem

Let $`s=s(n)`$ grow without bound with $`s\le n/100`$. Allow any integer budget from zero to $`n`$. Put

```math
x_n=\frac{L-s/4}{\sqrt{s}}.
```

**A bounded number of copies suffices exactly when the normalized excess is eventually bounded above.** Equivalently,

```math
\limsup_{n\to\infty} x_n \lt +\infty .
```

The detector can therefore erase a quarter of the depth deficit, plus any fixed multiple of its square root. The required constant number of copies can depend strongly on that multiple and on the confidence. The range $`s\le n/100`$ is sufficient. Its endpoint is not claimed optimal.

### Achievability

Use the [code state and completion test](completion.md). It accepts the target with certainty. For any fixed real $`c`$, if $`L\le s/4+c\sqrt{s}`$ eventually, its worst one-shot acceptance probability on the null obeys

```math
\limsup_{n\to\infty} p_{\rm null}
\le q(c)=\frac{1+\Phi(4c)}{2},
```

where $`\Phi`$ is the standard normal distribution function. This is a bound, not an exact acceptance curve. [Small cuts](cuts.md) reduce the problem to counting Bell outcomes, [large cuts](codes.md) are controlled by entanglement across every large partition, and the [window argument](window.md) proves the bound at finite offsets.

Certify only when every shot passes. For any integer $`K`$ with $`q(c)^K\lt\epsilon`$, the required guarantee then holds for all sufficiently large sizes. Indeed, passing each time requires every independent full outcome to fall in its allowed neighborhood, whatever the detector's history. At $`L=\lfloor s/4\rfloor`$, eleven copies suffice asymptotically for a 5% false certification limit since $`(3/4)^{11}\lt0.05`$. No finite onset size is implied by this asymptotic calculation.

### Necessity

The [reported-record coupling](converse.md) gives, for every target and menu, a null state and two legal detectors for which the sum of the two errors of any decision rule using at most $`K`$ copies is at least

```math
\Pr\{\mathrm{Bin}(s,1/4)\le L\}^{K}.
```

If the normalized excess is unbounded above, it tends to positive infinity along some subsequence. There this lower bound tends to one for every fixed copy budget. This proves necessity even for sequences that oscillate.

## Interpreting a loss budget

For a fixed fractional margin below a quarter, worst null acceptance tends to one half for this test. A product eigenstate in a valid outcome of one setting always achieves at least one half. For a fixed fractional margin above a quarter, any fixed advantage requires exponentially many copies in $`s`$. Even two sequences with the same limiting ratio can behave differently. Rounding down $`s/4`$ allows bounded copies, whereas rounding down $`s/4+s^{2/3}`$ does not.

The theorem optimizes over the choice of target. A generic entangled state need not work. The experiment certifies a lower bound on depth, without identifying the state or its partition.

[Next · Completing a record](completion.md) · [Overview](../README.md)
