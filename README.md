# Entanglement depth under erasure

**How much entanglement can two measurement settings certify if a detector chooses which results to hide?**

Suppose we want to certify that the depth of an n-qubit state exceeds $`n-s`$. A detector may erase up to $`L`$ individual results per shot after seeing the setting and every outcome. The erased positions are visible. All retained bits are correct.

**The leading budget is one erased result per four qubits of depth deficit.** At fixed confidence, a bounded number of copies suffices for a suitable target exactly when

```math
\limsup_{n\to\infty}\frac{L-s/4}{\sqrt{s}}\lt+\infty .
```

This holds for growing $`s\le n/100`$ with two fixed trusted product bases on fresh copies. The positive result uses a family of code states. The impossibility result applies to every target and any such pair of bases. The null includes mixtures over different partitions into blocks of at most $`n-s`$ qubits.

| Allowed loss per shot | Consequence |
| --- | --- |
| A fixed fraction below $`s/4`$ | Worst false acceptance of one test tends to one half. |
| $`\lfloor s/4\rfloor`$ | Eleven shots suffice for a 5% false certification limit at sufficiently large sizes. |
| $`s/4+c\sqrt{s}`$ rounded down, c fixed | A constant number still suffices. It can depend strongly on c. |
| A fixed fraction above $`s/4`$ | Any constant distinguishing advantage requires at least exponentially many copies in s. |

[Exact theorem and error bounds](science/model.md) · [Run the checks](verification/README.md) · [Reading guide](learning/BRIDGE.md)

## The test

1. Choose a known binary code C with the [distance and cut properties](science/codes.md). The target is the uniform superposition of its words.
2. On each fresh copy, choose at random to measure every qubit in Z or every qubit in X.
3. Use the known erasure mask. Check whether the surviving bits can be completed to a word of C in Z, or its dual in X. Certify only if every shot passes.

The ideal state always passes. Binary elimination takes $`O(n^3)`$ bit operations per shot with dense matrices. The [implementation](verification/completion.py) uses the reported positions directly. Selecting and validating a target is a separate cost.

## Why a quarter?

**Achievability.** A shallow component factors across a cut. On small cuts, its ability to pass both tests reduces to the number of ideal Bell outcomes between two separable registers. Each missing bit can hide one discrepancy per basis. At a quarter, the resulting count threshold meets the maximum separable mean. Partial transposition controls the fluctuations there. A separate rank bound handles every larger cut.

**Converse.** A local measure-and-prepare channel can detach s sites while producing the same statistics as independent flips at rate one quarter on those sites in either setting. By hiding the discrepancies, two admissible detectors make even the visible masks agree with high probability above the window.

The result concerns depth under classical erasures, with no fair-sampling assumption. It leaves the optimal error at fixed copy count undetermined. It does not address physical loss before measurement.

## Read and reproduce

- Start with [the experiment](science/model.md) and [the completion rule](science/completion.md).
- Follow [small cuts](science/cuts.md), [random targets and large cuts](science/codes.md), then [the fluctuation bound](science/window.md).
- Read [the universal simulation](science/converse.md) independently.
- Compare [prior results](references/RELATED_WORK.md) and [bibliography](references/references.bib).
- Study the [graph-state bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md). A [source map](llms.txt) gives shorter routes.

Run the deterministic finite examples with Python 3.10 or later and no third-party packages.

```sh
python3 verification/check.py
```

The examples check masks, spectra, distinguishable errors, Bell-count polynomials and complete reported distributions. The asymptotic claims rest on the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
