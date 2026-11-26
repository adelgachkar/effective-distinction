# Empirical Falsification and Model Testing

## Epistemic Scope

The philosophical concept of a semantic null (an unmarked or pre-operational ground) is retained as philosophical framing only. It is an ontological reference to the horizon of meaning, whose proof is unavailable because proof, logic, and thought already presuppose meaning. Semantic null therefore has no operational definition here and is distinct from every computational null model. Constraint/law interpretations are conceptual hypotheses, not computational results.

Tests can falsify or fail operational distinctions, not the ontological ground of meaning. The codebase does not compute, simulate, or prove that ground.

## Operational Baseline Requirement

A computational comparison must specify, before interpretation: (1) a concrete baseline state/configuration; (2) graph, node set, adjacency and boundary treatment; (3) parameters and update rule; (4) measured observable and its numerical definition; and (5) comparison criterion. A possible baseline is the same graph and parameters with zero connection and a gauge-equivalent reference state, but this is a proposal, not an implemented universal null. The baseline must be computable from the stated variables; it is not defined by permanent conservation or maximal symmetry.

A computational null model is therefore a declared model configuration used for comparison, while semantic null is strictly philosophical framing. They must not be conflated.

## Existing Computational Checks

The current test suite checks wrap boundaries/periodicity, gauge invariance of link mismatch and cycle holonomy, zero flux for a compatible state, oriented endpoint update and conservation on closed internal edges, selected validation failures, and unique simple-cycle enumeration. Tolerances such as 1e-12 are local to individual assertions or implementation checks; they are not a global model epsilon and do not establish absence of all contradiction.

## Proposed Protocols and Observables

Falsification protocols and observables below are proposals unless an explicit test implements them. Candidate measurements include link mismatch, holonomy, density variance, relaxation time, response amplitude, and coupling dependence. A protocol may perturb a declared baseline, apply a fixed update, and compare a predeclared observable. Numerical outcomes can challenge an operational model distinction, but they do not constitute physical falsification, empirical confirmation, or a test of the ontological horizon of meaning.

A physical test would additionally require a target system, mapping from variables to measured quantities, parameter values, predicted magnitude and uncertainty, and an observation capable of contradicting the prediction. No physical falsification or empirical confirmation is claimed here.
