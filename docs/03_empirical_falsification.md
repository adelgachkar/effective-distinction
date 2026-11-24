# Empirical Falsification and Model Testing

## 1. Purpose

The purpose of this document is to prevent the ED framework from becoming a
 purely narrative construction. Every proposed mechanism must produce a
 measurable computational consequence or a possible observational distinction.

## 2. Null Model

The first comparison must be made against a null model.

A suitable null model may contain:

- the same graph topology;
- the same number of nodes;
- the same boundary conditions;
- the same numerical precision;
- no nontrivial connection field;
- or a gauge-equivalent configuration with identical observables.

The null model must be specified before interpreting a result.

## 3. Testable Computational Questions

The initial tests should answer:

1. Does the implementation preserve gauge invariance?
2. Does an antisymmetric edge current conserve the total node quantity?
3. Does a perfectly compatible configuration remain stationary under the selected
   update rule?
4. Does a nonzero loop mismatch produce a reproducible response when, and only
   when, a dynamical law couples to it?
5. Does the response survive changes in numerical resolution?
6. Is the response distinguishable from a boundary artifact or numerical error?

## 4. Candidate Observables

Possible observables include:

- maximum absolute link mismatch;
- loop holonomy;
- relaxation time;
- total density;
- density variance;
- loop-order parameter;
- graph spectral quantities;
- response amplitude after a controlled perturbation;
- dependence on coupling strength.

Each observable must have a precise mathematical definition.

## 5. Symmetry-Breaking Protocol

A basic protocol is:

1. construct a graph with a symmetric reference state;
2. apply a controlled perturbation;
3. evolve the system using a fixed update rule;
4. measure the response;
5. repeat with the perturbation removed;
6. compare the result with the null model.

The phrase "symmetry breaking" should not be used unless the symmetry group and
the broken transformation are explicitly defined.

## 6. Conservation Protocol

If \(\rho_i\) is interpreted as a conserved node quantity, define an
antisymmetric current:

\[
I_{ij}=-I_{ji}.
\]

For the continuity equation

\[
\frac{d\rho_i}{dt}
+
\sum_j I_{ij}
=0,
\]

the total quantity satisfies:

\[
\frac{d}{dt}\sum_i\rho_i=0,
\]

provided that the sum includes all internal links and boundary fluxes are either
absent or explicitly accounted for.

A numerical implementation must test the conservation error:

\[
\epsilon_{\mathrm{cons}}=
\left|
\sum_i \rho_i(t)-
\sum_i \rho_i(0)
\right|.
\]

## 7. Falsification Conditions

A particular ED implementation should be considered unsuccessful if:

- gauge-equivalent states produce different gauge-invariant observables;
- conservation fails when antisymmetric internal currents are used;
- the supposedly stationary reference state evolves without a declared
  instability;
- results depend primarily on time step or floating-point precision;
- the effect disappears when boundary artifacts are removed;
- no observable distinguishes the proposed mechanism from the null model.

## 8. Relation to Physical Observation

A computational effect is not automatically an empirical prediction.

To become physically testable, the model must specify:

- the physical system to which it applies;
- the mapping from model variables to measured quantities;
- the parameter values;
- the predicted magnitude;
- the uncertainty range;
- and an observation that could contradict the prediction.

Until then, ED remains a phenomenological computational framework.

## 9. Reporting Standard

Every experiment or simulation report should include:

- the exact configuration;
- graph topology;
- initial conditions;
- parameters;
- integration method;
- time step;
- stopping criterion;
- random seed, if applicable;
- observables;
- baseline comparison;
- numerical error estimates;
- and the limitations of the interpretation.

## 10. Scientific Status

The goal of falsification is not to defend the ED framework. The goal is to
determine which parts, if any, produce robust and useful behavior under
controlled tests.
