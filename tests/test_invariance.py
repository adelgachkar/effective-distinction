"""Gauge invariance checks for link mismatch and cycle holonomy."""
from math import isclose
from src.invariants import angle_difference, link_invariant, loop_holonomy, transformed_fields


def test_link_invariant_is_unchanged_by_local_gauge_shift() -> None:
    phases = {0: 0.25, 1: 1.10}
    connections = {(0, 1): 0.40}
    shifted = {0: 2.20, 1: -0.70}
    p2, a2 = transformed_fields(phases, connections, shifted)
    original = link_invariant(phases[0], phases[1], connections[(0, 1)])
    transformed = link_invariant(p2[0], p2[1], a2[(0, 1)])
    assert isclose(angle_difference(transformed, original), 0.0, abs_tol=1e-12)


def test_loop_holonomy_is_gauge_invariant() -> None:
    phases = {0: 0.10, 1: 1.20, 2: 2.40}
    connections = {(0, 1): 0.20, (1, 2): -0.35, (2, 0): 0.15}
    shifts = {0: 1.70, 1: -0.40, 2: 0.90}
    p2, a2 = transformed_fields(phases, connections, shifts)
    cycle = (0, 1, 2)
    original = loop_holonomy(phases, connections, cycle)
    transformed = loop_holonomy(p2, a2, cycle)
    assert isclose(angle_difference(transformed, original), 0.0, abs_tol=1e-12)
