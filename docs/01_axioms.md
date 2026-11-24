# Axioms and Operational Definitions

## Status

This document defines the conceptual starting point of the Effective Distinction
(ED) project. The statements below are research hypotheses and modeling choices,
not established physical laws.

## 1. Purpose

The project investigates whether observable structure and dynamics can be
represented as the response of a relational network to locally incompatible
constraints.

The central question is:

> Can effective distinctions generate reproducible dynamical behavior without
> being interpreted as independent material substances?

## 2. Epistemic Position

The ED framework must distinguish among three levels:

1. **Established physics**  
   Results supported by accepted theory and reproducible evidence.

2. **Mathematical structure**  
   Definitions, identities, invariants, and theorems that follow from the
   selected model.

3. **Phenomenological hypothesis**  
   A possible interpretation of the mathematical structure as a model of
   physical reality.

A mathematical result must not be presented as experimental confirmation of the
physical hypothesis.

## 3. Model Is Representation, Not Nature

Mathematics in this project is a model or representation of selected, targeted
regularities; it is not reality itself and must not be conflated with nature.
The graph, variables, equations, and observables describe what the model makes
explicit, subject to its definitions and assumptions. Agreement within the
model therefore establishes a property of the representation, not by itself a
property of the world.

The pressure-temperature relationship is an illustrative analogy only. It can
help convey how a compact description may track a regularity without being the
underlying phenomenon, but it is not evidence, derivation, or a claim that the
ED variables are thermodynamic quantities.

In this framework, a transition is described operationally as **constraint formation/alignment** within the representation. Treating constraint formation/alignment as an account of physical transitions is tagged as a **conceptual hypothesis**, requiring independent specification and falsifiable evidence.

## 4. Relational Substrate

The primitive object of the model is an oriented graph:

\[
\mathcal{G} = (\mathcal{V}, \mathcal{E}),
\]

where:

- \(\mathcal{V}\) is a set of nodes;
- \(`\mathcal{E}`\) is a set of oriented links;
- each node may carry a local state;
- each link may carry a relational connection.

The graph is a modeling substrate. It is not automatically identified with
physical space, spacetime, vacuum, or quantum fields.

## 5. Formal Distinction

A formal distinction is a difference between two labels, states, or parameters.
It becomes an **effective distinction** only if it changes an observable of the
model or changes the subsequent evolution.

A difference that can be removed by a permitted reparameterization is not, by
itself, an effective physical distinction.

## 6. Local Phase

Each node \(i\) may carry a phase:

\[
\phi_i \in \mathbb{R}/2\pi\mathbb{Z}.
\]

The phase is periodic. Therefore, \(\phi_i\) and
\(\phi_i + 2\pi n\) represent the same phase state.

The interpretation of \(\phi_i\) is deliberately left open. It may represent an
internal cyclic state, an order parameter, or a computational variable. It is
not assumed to be an electromagnetic phase.

## 7. Link Connection

An oriented link \(i,j\) carries a connection variable \(A_{ij}\).

For a reversed orientation, the minimal convention is:

\[
A_{ji} = -A_{ij}.
\]

This antisymmetry is a modeling convention and must be explicitly enforced in
implementations that require both orientations.

## 8. Gauge-Invariant Link Difference

The basic relational quantity is:

\[
\Theta_{ij}=
\operatorname{wrap}\left(\phi_j-\phi_i-A_{ij}\right),
\]

where `wrap` maps an angle to a selected principal interval, such as
\((\-\pi,\pi]\).

Under the local transformation

\[
\phi_i' = \phi_i+\lambda_i,
\]

\[
A_{ij}' = A_{ij}+\lambda_j-\lambda_i,
\]

we obtain:

\[
\Theta_{ij}'=\Theta_{ij}.
\]

This invariance is a mathematical property of the model. It does not establish
that a corresponding physical gauge field exists.

## 9. Effective Distinction

Within the ED model, an effective distinction is present when at least one of
the following occurs:

- a gauge-invariant link quantity changes;
- a loop holonomy changes;
- a coupling coefficient changes the response of the network;
- a specified observable changes under the perturbation;
- the evolution leaves the reference state according to an explicitly defined
  update rule.

A nonzero parameter difference is not sufficient unless it produces a
model-independent observable difference.

## 10. Dynamics Is Not Assumed

The existence of a nonzero loop quantity does not automatically imply motion,
energy transfer, force, or physical time evolution.

A dynamical claim requires:

1. a state space;
2. an evolution parameter;
3. an update law or differential equation;
4. initial conditions;
5. measurable observables;
6. a comparison with a null or symmetric model.

## 11. Research Discipline

Every future result must state whether it is:

- a definition;
- an algebraic identity;
- a numerical observation;
- a model-dependent interpretation;
- or a proposed physical prediction.

The project should prefer a weaker claim that can be tested over a stronger
claim that cannot be falsified.
