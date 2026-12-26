# Small cuts become logical Bell pairs

The [completion test](completion.md) admits many errors. Counting every admissible error against the overlap bound for a small cut loses the desired constant. Instead we identify what those errors can do on the two sides of the cut.

## Find one cut per component

Fix a product component of a state of depth at most $`n-s`$. If a block has size between $`s`$ and $`n-s`$, group it against the rest. Otherwise every block has size below $`s`$. Accumulate whole blocks until the size first reaches $`s`$, ending below $`2s`$. In either case the smaller side A of this cut has size $`s\le m\le n/2`$, since $`s\le n/100`$. Denote the other side by B.

A bound uniform over these product components extends to their mixtures even though the cut can change. The apparatus need never find the cut. For now assume

```math
m+2L\lt d,\qquad d=\min\{d(C),d(C^\perp)\},
```

where distance is minimum nonzero weight. [Larger cuts](codes.md) have a different proof.

## An encoded maximally entangled state

There is no nonzero word of either code supported entirely in A. Projection of C onto A is surjective, since a nonzero annihilator would be a dual word supported on A. Choose a linear lifting $`a\mapsto(a,Fa)`$ into C. Put $`D=\{b:(0,b)\in C\}`$. The cosets $`Fa+D`$ for different a are disjoint, since an intersection would give a nonzero word on A alone. Consequently

```math
V|a\rangle=|Fa+D\rangle,\qquad
|C\rangle=2^{-m/2}\sum_a |a\rangle V|a\rangle .
```

A coset ket denotes its normalized uniform superposition. Thus V is an isometry on m qubits. In these coordinates the target is m copies of $`|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2`$, with one half of each pair encoded in B.

## Different errors on B occupy orthogonal spaces

For each B Pauli $`W=X^{e_B} Z^{f_B}`$ with both weights at most L, consider the range of $`WV`$. For distinct such labels W and U,

```math
V^\dagger W^\dagger U V=0.
```

To see this, test this matrix against every m-qubit Pauli P using

```math
\langle C|P\otimes W^\dagger U|C\rangle
=2^{-m}\mathrm{Tr}(P^{\mathsf T}V^\dagger W^\dagger U V).
```

A nonzero expectation requires the full X label in C and the full Z label in its dual, by translation of the support and summation of the phases. Each label has weight at most $`m+2L`$ separately. Both must vanish by distance, contradicting distinct B labels. Transposed Paulis span all matrices, proving the identity. Bounding each label separately avoids charging a Y twice within a single basis.

The strict inequality matters. In the [24-qubit check](../verification/README.md), six sites of a weight-eight word lie on A. With one allowed error, the two remaining sites give indistinguishable B corrections. Replacing the strict condition by equality would fail.

## Decode only in the proof

Project B locally onto those orthogonal ranges and their complement. The joint projector Q from the [completion argument](completion.md) is a sum of orthogonal projectors onto admissible translates. Each such vector is entirely within a single B sector, so this projection leaves its total weight unchanged. The complement contributes zero. Within a sector, undo W and apply the inverse of V on its image. These local operations preserve separability across the cut, even after conditioning on the sector.

Each accepted basis vector becomes a product of Bell states with Pauli labels on A. At most L X labels and L Z labels differ from zero. Even if their supports are disjoint, at least $`m-2L`$ pairs are in the ideal Bell state. Therefore the joint acceptance probability is bounded by the largest probability of

```math
H\ge m-2L
```

over states separable between the two m-qubit registers. Here H counts ideal outcomes of the m parallel Bell tests. The m pairs need not be independent. Dropping the two separate weight constraints is a relaxation, which is one reason our critical-window probability need not be optimal.

## Below the transition

On any j specified pairs, success on the entire subset projects onto a maximally entangled vector of dimension $`2^j`$. A product vector across the cut has squared overlap at most $`2^{-j}`$ by Cauchy–Schwarz. Partial trace and convexity give the bound for separable inputs. Expanding the product of the generating factors with nonnegative coefficients as in [Thermal Graph-State Scheduling, §4](https://github.com/GoGoKo699/Thermal-Graph-State-Scheduling/blob/7f5b2ac5dc98a50b089081043dcf8b00f2a1d2c4/science/scheduling-converse.md#L43-L77) gives, for $`t\ge0`$,

```math
\mathbb E e^{t(H-m/2)}\le\cosh(t/2)^m\le e^{mt^2/8}.
```

Markov's inequality with the minimizing t gives, for $`L\lt s/4`$,

```math
\Pr(H\ge m-2L)
\le e^{-2(m/2-2L)^2/m}
\le e^{-2(s/2-2L)^2/s}.
```

The last step uses that $`(m/2-2L)/\sqrt m`$ increases with m. This estimate becomes one at the transition. The [fluctuation argument](window.md) keeps a gap even there.

[Next · Controlling every large cut](codes.md) · [Theorem](model.md)
