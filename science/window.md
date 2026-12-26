# Why bounded copies still suffice at a quarter

The mean allows half of the logical Bell tests to succeed on a separable state. At the erasure threshold the [small-cut argument](cuts.md) needs to bound the probability of obtaining at least half. A mean bound alone allows this probability to be one. Partial transposition reveals a fluctuation that cannot be removed by correlating the pairs.

## A Bell-count bound

On m pairs of qubits write $`P_i`$ for the projector onto $`|\Phi^+\rangle`$ on pair i. Measure these commuting projectors and let H count successes. Suppose the state has positive partial transpose (PPT) across the partition into the two registers. This includes all separable states, since transposing one side of a product preserves positivity.

For any fixed real a, uniformly over such states,

```math
\limsup_{m\to\infty}
\Pr\left(\frac{2H-m}{\sqrt m}\ge a\right)
\le 1-\Phi(a).
```

Here $`\Phi`$ denotes the standard normal distribution function. The bound is sharp for this Bell count. The product input with every qubit in state zero gives independent fair successes, so the central limit theorem attains it. This sharpness concerns H alone. Passing the two separate weight constraints can be harder.

## What partial transposition gives

Let $`\Gamma`$ denote transposition of the second register in the computational basis. The identity $`P_i^\Gamma=F_i/2`$ follows by expanding the Bell projector, where $`F_i`$ swaps the qubits in the pair. Its eigenvalues as a swap are +1 on the symmetric space and −1 on the singlet.

On the physical state $`\rho^\Gamma`$, count the number R of singlet outcomes in the simultaneous swap measurement. Move the transpose across the trace in the generating function of H. Because factors act on disjoint pairs, each factor can be transposed separately. For scalar z this gives

```math
\begin{aligned}
\mathbb E_\rho z^H
&=\mathrm{Tr}\left[\rho\prod_i (I+(z-1)P_i)\right]\\
&=\mathbb E_{\rho^\Gamma}
\left[\left(\frac{1+z}{2}\right)^{m-R}
\left(\frac{3-z}{2}\right)^R\right].
\end{aligned}
```

The coefficient of z in the last base is negative. The integrand is **not a conditional probability generating function**. In particular we cannot couple the H tests to independent coins on the basis of this formula. [Exact coefficient checks](../verification/README.md) include correlated examples.

## A one-sided limit argument

Put $`Y_m=(2H-m)/\sqrt m`$. Take any sequence of PPT inputs. Pass to a subsequence on which $`R/\sqrt m`$ converges in distribution on the compactified interval $`[0,+\infty]`$ to a variable T. Compactness follows, for instance, by mapping u to $`u/(1+u)`$. Some mass may escape to infinity.

For fixed $`t\gt0`$, choose $`z=e^{2t/\sqrt m}`$. Eventually $`1\lt z\lt3`$. The identity above yields

```math
\mathbb E e^{tY_m}
=\cosh(t/\sqrt m)^m
\mathbb E\left[\left(\frac{3-z}{1+z}\right)^R\right].
```

The first factor tends to $`e^{t^2/2}`$. The logarithm of the ratio, multiplied by $`\sqrt m`$, tends to $`-2t`$. Thus the functions of $`R/\sqrt m`$ in the second expectation converge uniformly to $`u\mapsto e^{-2tu}`$, assigning value zero at infinity. To see uniformity, use ordinary uniform convergence on each bounded interval and bound both tails by $`e^{-tu}`$ for sufficiently large m. Hence

```math
\mathbb E e^{tY_m}\longrightarrow
M(t)=e^{t^2/2}\mathbb E[e^{-2tT}\,\mathbf{1}_{T\lt\infty}].
```

This is the positive exponential transform of a **subprobability** measure $`\mu`$. Draw an independent standard normal G and retain the value $`G-2T`$ only on the event that T is finite.

### Recovering upper tails without losing mass incorrectly

If $`M(1)=0`$, the upper tail above any fixed a tends to zero by Markov's inequality. Otherwise tilt the probability law of $`Y_m`$ by the weight $`e^y`$ and divide by its mean. Under this new probability measure the moment generating function at $`|v|\lt1/2`$ tends to

```math
\frac{M(1+v)}{M(1)}.
```

This is the transform of $`e^y\mu(dy)/M(1)`$. The continuity theorem for moment generating functions gives weak convergence of the tilted laws. Equivalently, exponential moments at two opposite arguments give tightness, moments at slightly larger absolute arguments give uniform integrability on a smaller interval, and uniqueness of the transform identifies every limit.

Untilting on $`[a,\infty)`$ uses the bounded function $`e^{-y}\mathbf{1}_{y\ge a}`$. Its only discontinuity has zero mass because the finite part of the limiting law is a Gaussian mixture. Multiplying by the converging normalization gives

```math
\Pr(Y_m\ge a)\longrightarrow
\mu([a,\infty))\le\Pr(G\ge a).
```

Every subsequence admits the same argument after extraction. Choosing near-maximizing inputs would contradict this bound if it failed uniformly. This proves the Bell-count statement. The tilt is needed because a leftward escape of mass is allowed. For example, a register of pairs prepared in 01 has H equal to zero deterministically.

## Back to the detector

Suppose $`L\le s/4+c\sqrt{s}`$ for fixed real c. For sufficiently large s, the function $`u/4+c\sqrt{u}`$ increases for $`u\ge s`$. Therefore on any small cut of size $`m\ge s`$,

```math
H\ge m-2L\quad\Longrightarrow\quad
Y_m\ge\frac{m-4L}{\sqrt m}\ge -4c.
```

After [local sector decoding](cuts.md), each conditional state is separable, so the joint acceptance probability has limit superior at most $`\Phi(4c)`$. The estimate is uniform as $`m\ge s\to\infty`$. The [large-cut contribution](codes.md) vanishes uniformly. Taking convex mixtures and applying the [two-projector bound](completion.md) proves the claimed one-shot upper bound $`(1+\Phi(4c))/2`$.

At the central value c = 0, the worst null acceptance is at most three quarters asymptotically. These bounds leave the exact optimal error at a given copy count undetermined.

[Next · A universal obstruction](converse.md) · [Theorem](model.md)
