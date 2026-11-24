# Effective Distinction (ED)

[![Status: Conceptual framework](https://img.shields.io/badge/status-conceptual%20framework-blue.svg)](#epistemic-scope)
[![Python: 3.10+](https://img.shields.io/badge/python-3.10%2B-brightgreen.svg)](#installation-and-tests)

A small, testable computational scaffold for studying constrained phase differences on relational graphs.

## Project Purpose & Stance

- The project treats its mathematics as a map or representation of targeted regularities, not as nature or reality itself.
- The pressure-temperature relationship is an illustrative analogy only; it is not a derivation or evidence for the model.
- Transitions are represented as constraint formation or alignment; interpreting that representation physically remains a conceptual hypothesis requiring independent, falsifiable evidence.

## Epistemic scope

Effective Distinction is a **phenomenological hypothesis**, not an established physical theory. The implementation makes mathematical definitions explicit and tests their properties; passing tests do not establish that the model describes nature. Nonzero holonomy is a measure of relational mismatch, not by itself evidence of a physical force or evolution. Any physical interpretation requires independent, falsifiable evidence.

## Minimal model

Let an oriented edge connect nodes \(i\) and \(j\), with node phases \(\phi_i\) and antisymmetric connection \(A_{ij}=-A_{ji}\). The wrapped link mismatch is

\[
\Theta_{ij}=\operatorname{wrap}(\phi_j-\phi_i-A_{ij}).
\]

Under \(\phi_i\mapsto\phi_i+\lambda_i\) and \(A_{ij}\mapsto A_{ij}+\lambda_j-\lambda_i\), this quantity is gauge invariant. For a directed cycle \(C\), the holonomy is \(\Phi_C=\operatorname{wrap}(\sum_{(i,j)\in C}\Theta_{ij})\). The example coupling flux is \(I_{ij}=-K_{ij}\sin\Theta_{ij}\); density updates use the discrete continuity rule \(ho_i(t+\Delta t)=ho_i(t)-\Delta t\sum_j I_{ij}\), with each edge current interpreted consistently at both endpoints.

## Project layout

```text
effective-distinction/
├── README.md
├── docs/
│   ├── 01_axioms.md
│   ├── 02_holonomy_curvature.md
│   ├── 03_empirical_falsification.md
│   ├── effective_distinction_foundations.pdf
│   └── sdf_nonlinear_test_report.pdf
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   ├── dynamics.py
│   ├── graph.py
│   └── invariants.py
└── tests/
    ├── test_conservation.py
    ├── test_invariance.py
    └── test_symmetry_breaking.py
```

## Installation and tests

Requires Python 3.10 or newer. From this directory, install pytest and run:

```bash
python -m pip install pytest
python -m pytest -q
```

The package is imported as `src` when running tests from the project root. No runtime third-party dependencies are required.

## API overview

- `src.invariants`: angle wrapping, link mismatch, gauge transformations, and cycle holonomy.
- `src.graph.RelationalGraph`: undirected topology and enumeration of simple cycles.
- `src.dynamics`: oriented edge fluxes and density updates.
- `src.analysis`: cycle holonomies, an RMS holonomy statistic, and strain energy.

See `docs/` for the model notes and accompanying reports. The reports are reference material, not independent validation of the implementation.
