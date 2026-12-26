# From one missing bit to a depth limit

The first 11 milestones assemble the observation model and the quantum tools. The next 19 connect two different cut arguments, the fluctuation bound and a converse that has to reproduce the entire visible record. Each entry ends with the earlier milestones it uses and a reading link. The [bridge](BRIDGE.md) connects the background to the review by Hein and colleagues.

## Background and preliminaries

### M01 · What remains after a loss?

Start with a setting, a full binary string and a mask. Explain why an erasure is visible and how it differs from a false sign.

Starting point · [Experiment](../science/model.md#the-experiment)

### M02 · What does depth measure?

Distinguish block size from block count and allow partitions to vary between mixture components. This identifies the class to exclude.

Starting point · [Experiment](../science/model.md#the-experiment)

### M03 · Why can missing data introduce bias?

Compare an independently missing bit with one chosen after a parity failure. Explain why guarantees must hold under each possible detector.

M01, M02 · [Experiment](../science/model.md#the-experiment)

### M04 · How does a check matrix specify legal outcomes?

Relate its kernel to all allowed strings. Explain why each occurrence of an erased bit must receive the same value.

M01 · [Test](../science/completion.md#one-shared-completion)

### M05 · What does a change of basis do to a code state?

Pair the signs of a binary character to find the X support. Relate the two subspaces to the CSS stabilizers in Hein et al., §4.4.

M04 · [Test](../science/completion.md)

### M06 · What are the distinguishable Pauli labels?

Separate shifts of support from changes of phase. Count the coset pairs and connect the resulting basis to Hein et al., Proposition 3.

M05 · [Test](../science/completion.md#why-we-can-analyze-both-settings-at-once)

### M07 · What can a product vector reproduce?

Use the largest squared Schmidt coefficient to bound product overlap. Extend the argument by convexity so that mixed null components are covered.

M02 · [Target design](../science/codes.md#a-formula-for-the-spectrum)

### M08 · How is entanglement across a cut measured in bits?

Trace down the stabilizer average. Recover the rank exponent from local checks and distinguish it from the multiplicative Schmidt rank in Hein et al., Proposition 10.

M06, M07 · [Target design](../science/codes.md#a-formula-for-the-spectrum)

### M09 · Can successes on different Bell pairs be correlated?

Bound the probability of simultaneous ideal outcomes on a subset. Explain why this does not justify multiplying the individual probabilities.

M07 · [Cut argument](../science/cuts.md#below-the-transition)

### M10 · What changes under a partial transpose?

Transpose one half of a Bell projector to obtain half a swap. Explain why separability makes the transposed state positive.

M09 · [Window argument](../science/window.md#what-partial-transposition-gives)

### M11 · Why can depth be easier to certify than fidelity?

Use a single local X flip to exhibit indistinguishable records from orthogonal states. Identify which physical property is unchanged and which null must still be ruled out.

M03, M06, M08, M10 · [Test](../science/completion.md)

## Narrative and innovation

### M12 · What does the verifier compute?

Solve the remaining parity system and explain the obstruction in 1?0. Separate solving at known locations from choosing those locations.

M04, M11 · [Test](../science/completion.md#one-shared-completion)

### M13 · What can a selective eraser achieve?

Show that the least possible number of erasures for acceptance is the Hamming distance to the support. This gives an observable on full records.

M03, M12 · [Test](../science/completion.md#one-shared-completion)

### M14 · Why do two incompatible settings give commuting projectors?

Show that each accepted region is a union of whole cosets. Derive the intersection bound by inspecting the common eigenbasis.

M06, M13 · [Test](../science/completion.md#why-we-can-analyze-both-settings-at-once)

### M15 · Which cuts matter for mixed states?

Group whole blocks to find a suitable cut for each component. Explain why there is no union cost over mixture partitions.

M02, M14 · [Cut argument](../science/cuts.md#find-one-cut-per-component)

### M16 · How does a cut supply logical Bell pairs?

Use dual distance for surjectivity and primal distance for disjoint cosets. Identify the isometry encoding the other halves of the pairs.

M05, M08, M15 · [Cut argument](../science/cuts.md#an-encoded-maximally-entangled-state)

### M17 · When are errors on the large register distinguishable?

Test compressed Paulis against a complete matrix basis. Derive the strict distance condition and relate it to the 24-site collision in the finite checks.

M06, M16 · [Cut argument](../science/cuts.md#different-errors-on-b-occupy-orthogonal-spaces)

### M18 · What survives decoding a sector?

Explain why conditioning locally keeps a null cut separable. Count the ideal pairs forced by the two small error supports and identify what the relaxation drops.

M14, M17 · [Cut argument](../science/cuts.md#decode-only-in-the-proof)

### M19 · Where does one quarter first appear?

Expand the exponential moment using subset bounds. Compare the required success count with half the number of pairs and see where the resulting bound becomes trivial.

M09, M18 · [Cut argument](../science/cuts.md#below-the-transition)

### M20 · What defeats a distance-only design?

Form the direct sum of two good codes. Locate a cut of zero entanglement that defeats every small-cut guarantee on its own.

M08, M15 · [Target design](../science/codes.md#the-two-estimates-meet)

### M21 · How can one target control all large cuts?

Count low-weight words and then subspaces supported on a specified side. Explain why the latter bound survives summing over all subsets.

M08, M20 · [Target design](../science/codes.md#two-properties-of-a-random-subspace)

### M22 · Why can we count translates on a large cut?

Compare the logarithm of the neighborhood size with the cut entropy. Check how the two estimates cover every cut without a gap.

M07, M14, M21 · [Target design](../science/codes.md#the-two-estimates-meet)

### M23 · What does the swap count reveal?

Derive the generating polynomial for Bell successes. Explain why a negative coefficient rules out a conditional coin interpretation.

M10, M19 · [Window argument](../science/window.md#what-partial-transposition-gives)

### M24 · Where can probability mass escape?

Scale the singlet count by the square root of the pair count. Separate finite Gaussian shifts from shifts diverging to the left.

M23 · [Window argument](../science/window.md#a-one-sided-limit-argument)

### M25 · How does tilting recover a tail?

Use a positive exponential weight, normalize, and undo it on a half-line. Explain why the limiting measure has no atom at the endpoint.

M24 · [Window argument](../science/window.md#recovering-upper-tails-without-losing-mass-incorrectly)

### M26 · What confidence is achievable?

Combine the cut bounds, take mixtures and amplify with fresh shots. Relate the constant number of copies to the offset and the desired confidence.

M18, M22, M25 · [Experiment](../science/model.md#achievability)

### M27 · How can a shallow source imitate both bases?

Average two dephasings in a Bloch plane. Derive the common flip probability from contraction of both observed axes and bound the resulting block size.

M02, M05 · [Simulation](../science/converse.md#break-the-entanglement-on-s-sites)

### M28 · Can the mask itself expose the imitation?

Couple the two full strings, hide their discrepancies, and derive a legal detector on each side by conditioning on its own data.

M03, M27 · [Simulation](../science/converse.md#couple-both-masks-and-values)

### M29 · What survives adaptive choices across copies?

Couple histories until their first disagreement. Translate a binomial tail into a bound on the sum of testing errors.

M28 · [Simulation](../science/converse.md#the-statistical-limit)

### M30 · Where does bounded-copy certification end?

Contrast a fixed square-root offset with a two-thirds power offset. State the exact feasibility criterion, the measurement assumptions and what remains unknown about the best fixed-copy error.

M11, M26, M29 · [Experiment](../science/model.md#bounded-copy-theorem)

[Return to the overview](../README.md) · [Finite examples](../verification/README.md)
