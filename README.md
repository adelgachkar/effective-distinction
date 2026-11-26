# Effective Distinction (ED)

A Python computational scaffold for constrained phase differences on relational graphs. Version **0.1.1** (from `src/__init__.py`).

## Epistemic Scope

The foundational stance is: **Everything in the existential realm becomes meaningful with meaning, even thought itself** (هر چیزی در حیطه وجودی با معنا، معنادار می‌شود، حتی فکر). Meaning is therefore upstream of proof. Proving meaning is impossible in the external sense because proof, logic, and thought already presuppose meaning as their condition of possibility; an attempted external proof is logically circular or leads to an infinite regress. This is an ontological framing, not a computational theorem.

The project keeps two tiers distinct:

1. **Ontological Horizon:** Meaning is the unprovable condition of possibility and condition of intelligibility for proof, logic, thought, and any meaningful claim. The codebase neither computes, simulates, nor proves this foundational meaning.
2. **Operational Scope:** The codebase and tests strictly evaluate formal relational constraints, link invariants, loop holonomies, and node-density dynamics. They do not claim to compute, simulate, or prove foundational meaning, physical reality, or the ontological ground of meaning. Interpretations of constraint as the source of law and physical transitions as constraint alignment remain conceptual hypotheses.

## Model Convention

For oriented edge (i,j), Theta_ij=wrap(phi_j-phi_i-A_ij), with wrap range exactly [-pi,pi). Connection reversal follows A_ji=-A_ij; if both orientations are supplied they must be antisymmetric.

The implemented current is I_ij=-K_ij sin(Theta_ij). Each undirected edge current is stored once in a chosen orientation. The update is rho_i' = rho_i-dt*I_ij at its source and rho_j'=rho_j+dt*I_ij at its target. Conservation requires symmetric loop-free adjacency, internal flux edges, and no unaccounted boundary flux. Explicit Euler does not ensure density positivity.

## Layout

```text
effective-distinction/
|-- README.md
|-- pyproject.toml
|-- requirements-dev.txt
|-- docs/
|   |-- 01_axioms.md
|   |-- 02_holonomy_curvature.md
|   |-- 03_empirical_falsification.md
|   |-- effective_distinction_foundations.pdf
|   `-- sdf_nonlinear_test_report.pdf
|-- src/
|   |-- __init__.py
|   |-- analysis.py
|   |-- dynamics.py
|   |-- graph.py
|   `-- invariants.py
`-- tests/
    |-- test_conservation.py
    |-- test_invariance.py
    |-- test_quiescent_state.py
    |-- test_robustness.py
    `-- test_symmetry_breaking.py
```

## Install and Test

Runtime code has no third-party dependencies. The development-only dependency is pytest (pinned to ``pytest>=8.0.0`` in ``requirements-dev.txt``). The package metadata and Python requirement (``>=3.12``) are declared in ``pyproject.toml``.

POSIX shell:

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Windows PowerShell:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Tests cover gauge-invariance identities, wrap behavior, selected quiescent state, symmetry-breaking (zero-mismatch quiescence), oriented flux updates/conservation, input validation, and simple-cycle enumeration. Assertion tolerances are test-local (typically 1e-12), not a global model epsilon. Passing these tests demonstrates only the tested software properties; it does not prove physical claims, semantic foundations, or untested propositions. Falsification protocols and physical observables remain proposed unless expressly implemented and tested.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
