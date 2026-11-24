"""Gauge-invariant quantities for the Effective Distinction model."""
from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from typing import Hashable, TypeAlias

Node: TypeAlias = Hashable
Edge: TypeAlias = tuple[Node, Node]
PhaseMap: TypeAlias = Mapping[Node, float]
ConnectionMap: TypeAlias = Mapping[Edge, float]


def wrap_angle(angle: float) -> float:
    """Wrap an angle to the principal interval [-pi, pi)."""
    return (angle + math.pi) % (2.0 * math.pi) - math.pi


def angle_difference(first: float, second: float) -> float:
    """Return the wrapped angular difference ``first - second``."""
    return wrap_angle(first - second)


def link_invariant(phi_i: float, phi_j: float, a_ij: float) -> float:
    """Compute ``Theta_ij = wrap(phi_j - phi_i - A_ij)``."""
    return wrap_angle(phi_j - phi_i - a_ij)


def transformed_fields(
    phases: PhaseMap, connections: ConnectionMap, gauge_shift: PhaseMap
) -> tuple[dict[Node, float], dict[Edge, float]]:
    """Apply ``phi_i += lambda_i`` and ``A_ij += lambda_j - lambda_i``."""
    transformed_phases = {
        node: phase + gauge_shift.get(node, 0.0)
        for node, phase in phases.items()
    }
    transformed_connections = {
        (i, j): value + gauge_shift.get(j, 0.0) - gauge_shift.get(i, 0.0)
        for (i, j), value in connections.items()
    }
    return transformed_phases, transformed_connections


def loop_holonomy(
    phases: PhaseMap, connections: ConnectionMap, cycle: Sequence[Node]
) -> float:
    """Return wrapped holonomy for an ordered, implicitly closed cycle.

    The first node is not repeated: ``(0, 1, 2)`` describes 0->1->2->0.
    Connections must be supplied in the direction traversed.
    """
    if len(cycle) < 2:
        raise ValueError("A cycle must contain at least two nodes.")
    total = 0.0
    for index, node_i in enumerate(cycle):
        node_j = cycle[(index + 1) % len(cycle)]
        if node_i not in phases or node_j not in phases:
            raise KeyError("Every cycle node must have a phase.")
        try:
            a_ij = connections[(node_i, node_j)]
        except KeyError as exc:
            raise KeyError(f"Missing directed connection {(node_i, node_j)!r}.") from exc
        total += link_invariant(phases[node_i], phases[node_j], a_ij)
    return wrap_angle(total)
