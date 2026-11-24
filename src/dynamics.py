"""Constraint-driven edge fluxes and discrete node continuity."""
from __future__ import annotations
import math
from collections.abc import Mapping
from typing import Hashable, TypeAlias
from .invariants import link_invariant

Node: TypeAlias = Hashable
Edge: TypeAlias = tuple[Node, Node]
PhaseMap = Mapping[Node, float]
ConnectionMap = Mapping[Edge, float]
CouplingMap = Mapping[Edge, float]
DensityMap = Mapping[Node, float]


def compute_coupling_flux(
    phases: PhaseMap, connections: ConnectionMap, couplings: CouplingMap
) -> dict[Edge, float]:
    """Compute ``I_ij = -K_ij sin(Theta_ij)`` for each coupling edge.

    A reverse connection is accepted with the antisymmetric convention
    ``A_ij = -A_ji``. Fluxes are returned only in the orientation of each key
    in ``couplings``; consumers must reverse the sign at the other endpoint.
    """
    fluxes: dict[Edge, float] = {}
    for (i, j), k_ij in couplings.items():
        if i not in phases or j not in phases:
            raise KeyError(f"Missing phase for nodes {i!r} or {j!r}.")
        if (i, j) in connections:
            a_ij = connections[(i, j)]
        elif (j, i) in connections:
            a_ij = -connections[(j, i)]
        else:
            raise KeyError(f"Missing connection for edge {(i, j)!r} or its reverse.")
        fluxes[(i, j)] = -k_ij * math.sin(link_invariant(phases[i], phases[j], a_ij))
    return fluxes


def step_node_densities(
    densities: DensityMap,
    fluxes: Mapping[Edge, float],
    adjacency: Mapping[Node, list[Node]],
    dt: float,
) -> dict[Node, float]:
    """Advance density by explicit Euler integration of the continuity rule.

    Adjacency is expected to list each undirected edge at both endpoints.
    Each oriented flux is counted positively when its key starts at the node,
    and negatively when its key ends there, so total density is conserved.
    """
    if not math.isfinite(dt) or dt < 0.0:
        raise ValueError("dt must be a finite, non-negative number.")
    new_densities = dict(densities)
    for node, neighbors in adjacency.items():
        net_outflow = 0.0
        for neighbor in neighbors:
            if (node, neighbor) in fluxes:
                net_outflow += fluxes[(node, neighbor)]
            elif (neighbor, node) in fluxes:
                net_outflow -= fluxes[(neighbor, node)]
        new_densities[node] = densities.get(node, 0.0) - dt * net_outflow
    return new_densities
