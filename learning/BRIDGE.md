# From graph states to incomplete measurement records

A parity check can fail even though every detector that fired gave the correct sign. To understand what a missing result can hide, first ask which complete strings the ideal state can produce.

## Reading route

Use M. Hein, W. Dür, J. Eisert, R. Raussendorf, M. Van den Nest and H. J. Briegel, [*Entanglement in Graph States and its Applications*](https://arxiv.org/pdf/quant-ph/0602096v1), version 1 (2006). The review connects stabilizer eigenvalues to entanglement across a cut. This project uses those connections to analyze a detector that sees the data before choosing what to erase.

| Read in the review | Bring to this experiment |
| --- | --- |
| [§2.2, Propositions 2–3](https://arxiv.org/pdf/quant-ph/0602096v1#page=15) | A label W records a pattern of eigenvalue signs. Here two cosets record the X and Z patterns. Equation (30) gives the stabilizer average. |
| [§4.4](https://arxiv.org/pdf/quant-ph/0602096v1#page=40) | A local basis change relates two-colorable graph states and CSS states. The binary subspace C fixes the axes used here. |
| [§6](https://arxiv.org/pdf/quant-ph/0602096v1#page=45) and [§7, Proposition 10](https://arxiv.org/pdf/quant-ph/0602096v1#page=51) | The review's logarithmic Schmidt rank becomes b(A). The ordinary rank is two raised to this power. |
| [§10, Proposition 25](https://arxiv.org/pdf/quant-ph/0602096v1#page=82) | Partial transposition changes eigenvalues. Here the transpose moves from a state to an observable counting Bell outcomes. |

## One state in two languages

Consider the code with words 000 and 111. Its superposition is a three-qubit GHZ state. Applying X on all sites exchanges the two words. Z on any two sites multiplies either word by +1. These are the two types of stabilizers. Their roles in the two records are easy to exchange by mistake.

* Measuring Z gives equal bits. Two Z outcomes with opposite signs are decisive even if the third result is erased.
* Measuring X gives even parity, since the product of all three signs is +1. If one result is erased, every surviving pair can be completed.

For a general code the X stabilizers come from C and the Z stabilizers from its dual. Thus the **Z outcomes** belong to C and the **X outcomes** to its dual. The check matrix in either setting has rows from the opposite space. The [seven-site example](../verification/README.md) checks both directions. The three-qubit example teaches the record rule and does not have the distances needed for the scaling theorem.

## Counting bits of entanglement

Trace out the third GHZ qubit. The remaining two have equally weighted possibilities 00 and 11. Only one independent stabilizer, ZZ, is confined to that pair. Subtract one check from two sites to obtain one bit of cut entanglement. In the [general formula](../science/codes.md#a-formula-for-the-spectrum) both types of confined check must be subtracted. Here each surviving eigenvalue is one half. A state separable across this cut has at most that overlap with the pure target.

A single translated target has the same spectrum. With erasures, the verifier accepts whole sets of translated targets. Multiplying the one-vector overlap by their number is useful on large cuts. On the smallest cuts it can give a bound greater than one.

## What the detector changes

The [small-cut proof](../science/cuts.md) separates errors on the larger register into orthogonal subspaces. Imagine reading that label locally and removing the corresponding error. In the resulting coordinates, a joint pass leaves at most L bit disagreements and L phase disagreements among m pairs. At least m − 2L must therefore be ideal Bell pairs. The verifier never carries out this decoding.

For m = 100 and L = 25 this lower bound is 50. A separable state can already have mean success count 50. The way past the mean is to ask how often the count must fall below 50. The [window proof](../science/window.md) uses the swap identity to bound fluctuations as the number of pairs grows. It gives an asymptotic guarantee, so the arithmetic example by itself is not a confidence calculation.

## Reading the converse in the laboratory frame

At a single site, toss a fair coin to decide whether to measure and reprepare along X or along Z. If the final readout is Z, the Z branch preserves the outcome law. The X branch produces a fair sign. The resulting channel on the record is a flip with probability one quarter. The same statement holds for X. The [converse](../science/converse.md) rotates this argument to any two axes, lifts it to correlated strings, and constructs erasure rules that agree even on the missing positions.

[Follow the 30 milestones](MILESTONES.md) · [Read the theorem](../science/model.md) · [Overview](../README.md)
