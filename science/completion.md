# From an incomplete string to two commuting tests

Let $`C`$ be a known binary linear subspace of length $`n`$ and dimension $`r`$. Its dual consists of strings with zero binary inner product against every word of $`C`$. We use a Calderbank–Shor–Steane (CSS) state

```math
|C\rangle=2^{-r/2}\sum_{u\in C}|u\rangle .
```

The verifier chooses between measuring every qubit in Z and measuring every qubit in X, with equal probabilities. Label the positive outcome by zero. The Z record is uniform on $`C`$. In the X setting the amplitude of string $`y`$ is proportional to the sum of $`(-1)^{u\cdot y}`$ over the code. All signs agree on the dual. Elsewhere a translation by a word of odd inner product pairs the signs off. Hence the X record is uniform on $`C^\perp`$.

## One shared completion

Let $`D`$ be the allowed subspace in the chosen setting. Given a mask $`E`$ and reported bits on its complement $`O`$, accept precisely when some word of $`D`$ has those reported bits. Use a check matrix $`M`$ whose kernel is $`D`$. Solve over the binary field

```math
M_E u_E=M_O y_O ,
```

where the subscripts on the matrices select columns. A mask of size above the promised budget is rejected. A separate guess for each parity can give a wrong answer. With legal words 000 and 111, the string 1?0 satisfies each neighboring equality for some choice of the middle bit. There is no common choice.

The ideal record supplies a solution under every allowed mask. Conversely, for a full string to pass under some mask, its Hamming distance to $`D`$ must be at most $`L`$. This condition suffices because the detector can hide the positions where the string differs from a nearest word. The ability to find such a word is granted to a worst-case detector. The verifier only solves for missing bits at **known** locations.

## Why we can analyze both settings at once

For binary strings $`e,f`$, write $`X^e Z^f`$ for the tensor product of the indicated Paulis, with X applied after Z. The states

```math
|e,f\rangle_C=X^e Z^f |C\rangle
```

form an orthonormal basis on taking one representative per pair of cosets $`(e+C,f+C^\perp)`$. Different first cosets have disjoint Z supports. Within one first coset, the inner product is a character sum that vanishes for distinct second cosets. Changing representatives only changes a global phase. There are exactly $`2^n`$ pairs.

Let $`P_Z,P_X`$ be the full-string neighborhood projectors for the respective measurements. On each basis vector just defined the two settings have supports equal to their respective cosets. Every string in a coset has the same distance to the allowed subspace. Thus the projectors are diagonal in this common basis, even though individual X and Z measurements are incompatible.

The range of $`Q=P_ZP_X`$ is the span of those translates admitting representatives with $`|e|\le L`$ and $`|f|\le L`$, where bars denote Hamming weight. For any state $`\rho`$, the worst single-shot probability of passing is

```math
p(\rho)=\tfrac12\mathrm{Tr}[\rho(P_Z+P_X)]
\le \tfrac12(1+\mathrm{Tr}[\rho Q]).
```

The inequality follows on each simultaneous eigenvector. We never ask the apparatus to measure both bases on one copy. Only the argument uses $`Q`$.

**A distinction from fidelity verification.** A single X flip on a target whose code distance exceeds one produces an orthogonal state. It preserves the X statistics, and one hidden Z outcome can conceal the flip. The enlarged intersection has to be tested against the entire depth-limited class. A fidelity gap for the complete records cannot do this. See the [comparison with prior work](../references/RELATED_WORK.md).

## Resource accounting

A generator in systematic form gives a preparation with $`r`$ Hadamards followed by at most $`r(n-r)`$ controlled-NOT gates into initially zero parity qubits, up to relabeling. This counts ideal gates with unrestricted connectivity. Preparing an accurate large target is a distinct experimental cost.

Verification consumes one prepared copy and one random setting bit per shot. Each qubit is read once. The dense check matrices use $`O(n^2)`$ bits and ordinary elimination costs $`O(n^3)`$ bit operations per shot. No coherent decoding, storage between shots or search over partitions is required. [Target selection](codes.md) uses a probabilistic existence argument. Certifying a given matrix's structural properties by exhaustive search may be expensive.

[Run the test](../verification/README.md) · [Next · Which cuts matter?](cuts.md)
