# One target for all partitions

Small cuts need [distance](cuts.md). Large cuts need substantial entanglement even when the partition is chosen after seeing the code. A single random binary subspace can meet both requirements.

## A formula for the spectrum

Write $`C_A`$ for the words of C supported entirely in A and $`(C^\perp)_A`$ for the corresponding dual subspace. View both as strings on the m sites of A. Define

```math
b(A)=m-\dim C_A-\dim (C^\perp)_A .
```

The nonzero squared Schmidt coefficients of the target across this cut are all $`2^{-b(A)}`$.

Indeed, the density matrix of the code state is the uniform average of the commuting products $`X^u Z^v`$ for $`u\in C`$ and $`v\in C^\perp`$. These operators fix the state, and their group average is a projector of trace one, since only the identity contributes to the trace. Partial trace removes every term with nonidentity support on B. The remaining terms form a group of size $`2^{m-b(A)}`$. Its average on A is a projector of rank $`2^{b(A)}`$. Normalizing it to trace one proves the formula.

All the translated states in the [joint projector](completion.md) have the same spectrum, because each translation is a product of local unitaries. The maximum squared overlap of any one of them with a product state across the cut is the largest squared Schmidt coefficient. The same bound holds for separable mixtures by linearity.

## Two properties of a random subspace

Choose C uniformly among subspaces of dimension $`r=\lfloor n/2\rfloor`$. With probability tending to one, both of the following hold simultaneously.

1. Both codes have minimum distance greater than $`0.10n`$.
2. For every $`m\le n/2`$ and every A of that size, each of the two dimensions subtracted in $`b(A)`$ is at most $`0.01n`$.

Here and below $`h_2`$ is binary entropy in bits. For the first claim, any fixed nonzero word lies in a uniform dimension-r subspace with probability $`(2^r-1)/(2^n-1)`$. The dual is uniform at dimension $`n-r`$. A union bound over the two codes and at most $`2^{n h_2(0.10)}`$ words of weight at most $`0.10n`$ tends to zero, since $`h_2(0.10)\lt 1/2`$. The volume bound follows by assigning Bernoulli probability 0.10 to each one. Every word in the ball has probability at least $`2^{-n h_2(0.10)}`$.

For the second claim set $`t=\lfloor0.01n\rfloor+1`$. If $`m\lt t`$, the event is impossible. Otherwise, counting ordered bases gives at most

```math
\prod_{i=0}^{t-1}\frac{2^m-2^i}{2^t-2^i}
\le B\,2^{t(m-t)}
```

candidate subspaces of dimension t supported in A. The finite constant $`B=\prod_{j\ge1}(1-2^{-j})^{-1}`$ exists because the sum of the discarded fractions converges. A given candidate is contained in a uniform dimension-u code with probability

```math
\prod_{i=0}^{t-1}\frac{2^u-2^i}{2^n-2^i}
\le 2^{-t(n-u)}
```

when $`u\ge t`$, and zero otherwise. This follows by exposing a basis of the candidate one vector at a time under a random invertible change of coordinates. For either dimension, $`m\le n-u`$. Summing over all subsets and both codes gives failure probability at most $`2 B\,2^{n-t^2}`$, which tends to zero. No independence between the code and its dual is needed.

## The two estimates meet

For $`L\le s/4+c\sqrt{s}`$ with fixed c and $`s\le n/100`$, eventually $`L/n\le0.0026`$. Fix a code satisfying both properties.

* If $`m\lt0.09n`$, then $`m+2L\lt0.10n`$. The [small-cut reduction](cuts.md) applies.
* If $`0.09n\le m\le n/2`$, then $`b(A)\ge0.07n`$. The number of joint-good basis vectors is at most the square of the radius-L ball volume. Even counting all representatives separately gives

```math
\mathrm{Tr}(\rho Q)
\le 2^{2n h_2(L/n)-b(A)}
\le 2^{-0.017n}
```

for a state separable across this cut, since $`2h_2(0.0026)\lt0.053`$. This union bound is over orthogonal translated vectors for one cut. There is no multiplicative cost for the possible partitions in the null, since each product component needs only its own cut.

**Why both conditions matter.** For n a multiple of four, take a direct sum of two good half-length codes. Both distances can exceed $`0.05n`$, far above the distance needed at the smallest cut. Yet the state factors across the two halves and belongs to the null. It passes with no losses. A distance check on its own would miss this example.

The probabilistic construction yields a known target once the matrix is chosen. A uniform full-rank generator can be sampled by rejection from binary matrices. The two sufficient conditions can be checked by enumeration if a deterministic guarantee on that particular target is needed. The polynomial cost of [testing reported records](completion.md) excludes such an exhaustive design check.

[Next · The square-root window](window.md) · [Theorem](model.md)
