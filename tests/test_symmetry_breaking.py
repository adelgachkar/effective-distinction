"""Zero-mismatch configurations have zero flux in this model."""
import math
from src.dynamics import compute_coupling_flux
from src.invariants import loop_holonomy


def test_uniform_zero_connection_state_is_quiescent() -> None:
    phases = {0: 0.5, 1: 0.5, 2: 0.5}
    cycle = (0, 1, 2)
    connections = {(0, 1): 0.0, (1, 2): 0.0, (2, 0): 0.0}
    couplings = {(0, 1): 1.0, (1, 2): 1.0, (2, 0): 1.0}
    assert math.isclose(loop_holonomy(phases, connections, cycle), 0.0, abs_tol=1e-12)
    fluxes = compute_coupling_flux(phases, connections, couplings)
    assert all(math.isclose(value, 0.0, abs_tol=1e-12) for value in fluxes.values())
