"""Holonomy and strain metrics for relational phase networks."""
from __future__ import annotations
import math
from collections.abc import Mapping, Sequence
from typing import Hashable, TypeAlias
from .invariants import link_invariant, loop_holonomy

Node: TypeAlias = Hashable
Edge: TypeAlias = tuple[Node, Node]
PhaseMap = Mapping[Node, float]
ConnectionMap = Mapping[Edge, float]


def compute_network_holonomies(
    phases: PhaseMap, connections: ConnectionMap, cycles: Sequence[Sequence[Node]]
) -> dict[tuple[Node, ...], float]:
    """Compute holonomy for each supplied ordered cycle."""
    results: dict[tuple[Node, ...], float] = {}
    for cycle in cycles:
        cycle_tuple = tuple(cycle)
        results[cycle_tuple] = loop_holonomy(phases, connections, cycle_tuple)
    return results


def effective_curvature_scalar(holonomies: Mapping[tuple[Node, ...], float]) -> float:
    """Return RMS wrapped holonomy, or zero for an empty mapping."""
    if not holonomies:
        return 0.0
    return math.sqrt(sum(value * value for value in holonomies.values()) / len(holonomies))


def total_strain_energy(
    phases: PhaseMap, connections: ConnectionMap, couplings: Mapping[Edge, float]
) -> float:
    """Return ``sum K_ij * (1 - cos(Theta_ij))`` over coupling edges."""
    energy = 0.0
    for (i, j), k_ij in couplings.items():
        if i not in phases or j not in phases:
            raise KeyError(f"Missing phase for nodes {i!r} or {j!r}.")
        if (i, j) in connections:
            a_ij = connections[(i, j)]
        elif (j, i) in connections:
            a_ij = -connections[(j, i)]
        else:
            raise KeyError(f"Missing connection for edge {(i, j)!r} or its reverse.")
        theta = link_invariant(phases[i], phases[j], a_ij)
        energy += k_ij * (1.0 - math.cos(theta))
    return energy
