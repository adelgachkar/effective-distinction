# Holonomy and Effective Curvature

## 1. Scope

This document defines loop observables on a discrete relational graph. The term
"curvature" is used initially in an effective and model-dependent sense. It
must not be identified automatically with spacetime curvature in general
relativity.

### 2. Directed Cycle

Let

\[
C=(i_0,i_1,\ldots,i_{n-1})
\]

be an ordered cycle. The final link is understood to be
\((i_{n-1},i_0)\).

For each directed link, define:

\[
\Theta_{ij}=
\operatorname{wrap}
\left(\phi_j-\phi_i-A_{ij}\right).
\]

## 3. Loop Holonomy

The discrete loop holonomy is:

\[
\Phi_C=
\operatorname{wrap}
\left(
\sum_{(i,j)\in C}\Theta_{ij}
\right).
\]

Because the node phases telescope around a closed loop,

\[
\sum_{(i,j)\in C}(\phi_j-\phi_i)=0,
\]

and therefore:

\[
\Phi_C=
\operatorname{wrap}
\left(
-\sum_{(i,j)\in C}A_{ij}
\right).
\]

This identity is an algebraic consequence of the definitions.

## 4. Interpretation

The following interpretation is permitted:

- \(\Phi_C=0\) indicates compatibility of the selected loop quantity modulo
  \(2\pi\);
- \(\Phi_C\neq 0\) indicates a nontrivial relational mismatch around that loop.

The following stronger statements are not permitted without additional evidence:

- nonzero holonomy proves a physical force;
- nonzero holonomy proves energy flow;
- nonzero holonomy proves spacetime curvature;
- nonzero holonomy necessarily produces time evolution.

## 5. Effective Curvature Observable

A possible effective curvature indicator is a normalized loop mismatch:

\[
\kappa_C = \frac{\Phi_C}{L_C},
\]

where \(L_C\) is a chosen combinatorial or physical length associated with the
cycle.

The definition of \(L_C\) must be stated explicitly. Different choices can
produce different effective curvature values.

## 6. Gauge Invariance

Under the local transformations

\[
\phi_i'=\phi_i+\lambda_i,
\]

\[
A_{ij}'=A_{ij}+\lambda_j-\lambda_i,
\]

each \(\Theta_{ij}\) remains invariant. Consequently, the loop holonomy
\(\Phi_C\) also remains invariant.

This invariance is one of the first computational tests of the framework.

## 7. Local Flatness and Global Structure

A network may have locally small link mismatches while still accumulating a
nontrivial loop mismatch over a sufficiently large cycle.

This provides a possible mathematical distinction between:

- local near-uniformity;
- global incompatibility;
- and scale-dependent observables.

However, this does not by itself establish a physical explanation for the
appearance of large-scale geometry.

## 8. Required Dynamical Extension

To connect holonomy to dynamics, the project must introduce an explicit rule,
for example:

\[
\frac{d\rho_i}{dt}
+
\sum_{j\in\mathcal{N}(i)} I_{ij}
=0,
\]

with a clearly defined antisymmetric edge current \(I_{ij}=-I_{ji}\).

One possible phenomenological choice is:

\[
I_{ij}=K_{ij}\sin(\Theta_{ij}),
\]

where \(K_{ij}\) is a coupling coefficient.

This is only a candidate model. It is not derived from the existence of
holonomy alone.

## 9. Numerical Diagnostics

A simulation should record at least:

- link mismatch \(\Theta_{ij}\);
- loop holonomy \(\Phi_C\);
- total density \(\sum_i \rho_i\);
- total model energy, if an energy function is defined;
- dependence on graph size and boundary conditions;
- dependence on coupling strength;
- sensitivity to initial conditions.

## 10. Current Limitation

The ED framework currently defines relational observables on a graph. It does
not yet derive:

- a Lorentzian metric;
- a universal signal-speed limit;
- a gravitational field equation;
- quantum entanglement;
- electromagnetic fields;
- or an experimentally confirmed cosmological geometry.
