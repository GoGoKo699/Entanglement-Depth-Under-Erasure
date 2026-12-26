# How a shallow state can reproduce the reported record

Fix **any** target state and two fixed settings of local qubit projective measurements. The null can use the same state on every shot, prepared without knowing which of the two settings will be chosen. We construct a pair of legal loss mechanisms, one for each hypothesis. The distinction between changing a state and hiding a classical bit is essential.

## Break the entanglement on s sites

Pick a fixed subset S of s qubits. At each of these sites take orthogonal unit vectors u and v spanning a plane containing the two measurement axes on the Bloch sphere. If they are parallel, any containing plane works. Apply independently at every site of S the channel

```math
\mathcal E=\tfrac12(\mathcal D_u+\mathcal D_v),
```

where each D measures in its axis and prepares the corresponding eigenstate. Conditional on the axis choices and the local outcomes, the s sites are singletons in a product with the remaining $`n-s`$ qubits. The unconditional mixture is therefore $`(n-s)`$-producible for $`1\le s\le n-1`$.

Dephasing projects the Bloch vector onto its axis. The average shrinks the plane by a factor of one half. For either measurement direction and its two effects $`M_b`$, the adjoint acts as

```math
\mathcal E^*(M_b)=\tfrac34 M_b+\tfrac14 M_{1-b}.
```

Expand the tensor product of the effects. In either setting the **whole string** on the shallow state has the same law as a target string with independent bit flips of probability one quarter on S. No independence assumption about the original outcomes was used.

## Couple both masks and values

For a fixed setting, sample a full target string U and an independent random flip set J according to that law. Form the shallow string V by toggling the bits of U on J. If $`|J|\le L`$, erase exactly J from each string. Otherwise report both full strings. The two reports agree completely whenever the budget suffices, including all the locations of missing data.

This joint construction specifies two admissible detectors. The target detector can simply sample J. The shallow detector, given its own actual V, samples J from the conditional law of the coupling given V and the setting. Concretely, for any proposed subset j of S use weights proportional to

```math
\Pr(J=j)\Pr_{\rm target}(U=V\oplus\mathbf{1}_j).
```

On zero-probability inputs define any legal behavior. Each mechanism acts solely on its own available data. It need neither receive the other string nor modify any retained bit. The minimax guarantee must cover these mechanisms even if sampling them is expensive.

## The statistical limit

Write $`F_s(L)=\Pr\{\mathrm{Bin}(s,1/4)\le L\}`$. Couple the verifier's private randomness across the two experiments. While the histories agree, the next chosen setting agrees and the conditional probability of continued agreement is at least $`F_s(L)`$. This also covers protocols that stop early, by ignoring unused copies. The total variation distance of the K-shot transcripts is therefore at most

```math
1-F_s(L)^K .
```

Any acceptance event has probability difference at most total variation. Its miss and false certification probabilities sum to at least $`F_s(L)^K`$. Thus if both errors are at most $`\epsilon\lt 1/2`$, then $`F_s(L)^K\le 2\epsilon`$.

* If $`(L-s/4)/\sqrt{s}\to+\infty`$, then $`F_s(L)\to1`$ by the binomial variance $`3s/16`$. Every fixed copy budget fails.
* If $`L\ge(1/4+\delta)s`$ with fixed positive $`\delta`$, Hoeffding's inequality gives $`1-F_s(L)\le e^{-2\delta^2 s}`$. Since total variation is at most K times this tail, a fixed advantage needs exponentially many copies or more.
* If $`(L-s/4)/\sqrt{s}\to c`$ for real c, the central limit theorem gives $`F_s(L)\to\Phi(4c/\sqrt3)`$. This yields a necessary copy bound inside the window. It need not match the sufficient constant from the [Bell-count calculation](window.md).
* If $`L\ge s`$, the two reported laws can coincide exactly at every copy count.

The one-quarter factor is tied to the two-dimensional plane of available axes. Adding independent settings that span the full Bloch sphere, requiring independently random losses or allowing joint quantum measurements changes the problem.

[The full statement](model.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
