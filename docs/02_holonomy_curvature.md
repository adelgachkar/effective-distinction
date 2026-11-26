# Holonomy and Effective Curvature

## Scope and Cycle Observable

Curvature here is an effective, model-dependent term, not automatically spacetime curvature. For an ordered closed cycle C, define Theta_ij=wrap(phi_j-phi_i-A_ij) and Phi_C=wrap(sum_C Theta_ij). Operationally, wrap(x)=(x+pi) mod 2pi - pi, with range exactly [-pi,pi). The phase differences telescope, giving Phi_C=wrap(-sum_C A_ij).

Zero holonomy means compatibility of this selected loop quantity modulo 2pi; nonzero means a relational mismatch on that loop. Neither establishes physical force, energy flow, spacetime curvature, or evolution.

## Curvature-Normalized Measure

A proposed measure is kappa_C=Phi_C/L_C. It is defined only when an explicit nonzero length L_C, its units, and its convention are supplied. Without that length it is only a proposed observable, not a computed curvature. Proposed measurements in this document are not necessarily implemented or tested.

## Gauge Invariance

Under phi_i'=phi_i+lambda_i and A_ij'=A_ij+lambda_j-lambda_i, each Theta and the resulting holonomy are invariant. This is an algebraic identity and is covered by the gauge-invariance tests.

## Dynamics and Oriented Current

The implemented candidate convention is I_ij=-K_ij sin(Theta_ij), and continuity is d rho_i/dt + sum_j I_ij=0. Each undirected coupling/flux is stored exactly once in a chosen orientation (i,j). It contributes +I_ij to the outgoing-current sum at i and -I_ij at j, hence the update removes dt*I_ij at i and adds it at j. It is not necessary to store a reverse key.

Total density conservation follows when adjacency is symmetric and loop-free, all flux edges are internal to that adjacency, and no boundary flux is omitted from the accounting. Boundary exchange must instead be explicitly included. Explicit Euler does not guarantee nonnegative densities.

A length-normalized curvature, physical interpretation, scale dependence, and other diagnostics remain proposals unless separately implemented and tested. This scaffold does not derive a metric, signal-speed limit, gravitational equation, quantum entanglement, electromagnetic field, or experimentally confirmed cosmology.
