# What changes when a detector can choose what to hide?

A **setting** specifies one basis at every site. A **record** contains the chosen setting, the positions of missing outcomes and all surviving bits. Here two settings are available. The detector sees the full string before it erases at most L entries per shot.

The distinction matters even for a single erasure. Take the uniform superposition over a binary linear code of minimum distance at least two. Apply a Pauli X to one site. The resulting state is orthogonal to the target. Its all-X measurement probabilities are unchanged, and erasing the affected outcome in the all-Z setting hides the only flipped bit. A verifier that always accepts the ideal target under these erasures must also accept this orthogonal state. The local Pauli preserves entanglement depth, so a depth certificate can still succeed.

## Two settings with complete records

[Tóth and Gühne, Theorem 7](https://arxiv.org/pdf/quant-ph/0501020v2#page=7) give graph stabilizer witnesses. [Zhou et al., Propositions 1–2 and Theorem 1](https://arxiv.org/pdf/1904.05001v2#page=4) combine bounds on product overlap across cuts with projectors for color classes. Their intactness criterion concerns the number of blocks. Entanglement depth limits the size of the largest block in a product decomposition.

[Dangniam, Han and Zhu, Theorem 5](https://arxiv.org/pdf/2007.09713v1#page=19) characterize two-setting Pauli verification of stabilizer states through local equivalence to Calderbank–Shor–Steane (CSS) states. For CSS subspaces, [Zheng et al., Eq. (14)](https://arxiv.org/pdf/2409.19699v2#page=5) give the uniform all-X or all-Z check used here with complete data. See also [Chen et al., Eq. (15)](https://arxiv.org/pdf/2410.12551v1#page=5) for the coloring construction. [Li et al., Theorem 1](https://arxiv.org/pdf/2612.17315v1#page=2) obtain the optimal verification gap of 1/2 for entangled graph states when local axes are restricted to X and Z. Many global settings can use that same pair of axes.

The completion test asks whether **one** assignment of the missing bits satisfies all checks in the chosen basis. Its joint acceptance space contains many orthogonal Pauli translates. The proof must bound the weight of that whole space on states of limited depth.

## What the proof uses

- **Larger cuts.** [Hein, Eisert and Briegel, Proposition 3](https://arxiv.org/pdf/quant-ph/0307130v7#page=7) relate graph-state entanglement to binary cut rank. [Smith and Leung, Theorem III.4](https://arxiv.org/pdf/quant-ph/0510232v2#page=5) give concentration for uniformly random stabilizer states at a fixed bipartition. Here a counting argument controls both a random binary code and its dual simultaneously across cuts of the CSS state.
- **Smaller cuts.** [Thermal Graph-State Scheduling, §4](https://github.com/GoGoKo699/Thermal-Graph-State-Scheduling/blob/7f5b2ac5dc98a50b089081043dcf8b00f2a1d2c4/science/scheduling-converse.md#L43-L77) bounds simultaneous Bell successes on each subset of pairs and expands the exponential moment. We use the bound for separable states. To apply it, we separate the possible errors on the larger side into orthogonal sectors and identify logical Bell tests within each sector.
- **Fluctuations.** The [review by Hein et al., Proposition 25](https://arxiv.org/pdf/quant-ph/0602096v1#page=82) treats partial transposition of graph-diagonal states. Here we transpose a product of Bell-count factors on an arbitrary input with positive partial transpose. The resulting signed polynomial and exponential tilt give a [Gaussian upper tail](../science/window.md) even when the subset moment estimate is trivial.
- **Converse.** The qubit channel with Bloch factors (1/2, 1/2, 0) is entanglement breaking by [Ruskai, Theorem 4](https://arxiv.org/pdf/quant-ph/0302032v3#page=4). Choosing its plane to contain both local axes produces a common flip probability of 1/4. A coupling hides the discrepancies and bounds the statistical distance between the two distributions of reported bits and erasure flags.

## Which losses are allowed?

[Skwara et al., Eqs. (4)–(8)](https://arxiv.org/pdf/quant-ph/0608058v2#page=2) bound how missing or added events bias a witness under efficiency constraints. [Viola et al., §3](https://arxiv.org/pdf/2301.13680v1#page=5) analyze discarding and assigning outcomes with untrusted detectors for two-qubit witnesses. [Lossy SWAP Entanglement Certification](https://github.com/GoGoKo699/Lossy-SWAP-Entanglement-Certification/blob/93430b0e61ccc5b507572e1b4d666862e1e15eb0/science/model.md#L5-L42) uses two-copy SWAP signs, independent masks and a Haar-distributed target.

Here every shot counts. Trusted local projective measurements precede coordinated erasure of individual results. For growing s with s ≤ n/100, the leading budget of s/4 erased bits per shot comes from matching the completion test against a simulation that applies to every target and any two fixed product bases. The depth claim excludes all mixtures of products over blocks of at most n − s qubits.

[Project overview](../README.md) · [BibTeX](references.bib)
