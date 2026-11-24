"""Conservation check for antisymmetric edge-current bookkeeping."""
import math
from src.dynamics import compute_coupling_flux, step_node_densities


def test_total_density_is_conserved_on_closed_network() -> None:
    adjacency = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
    phases = {0: 0.0, 1: 1.0, 2: 2.1}
    connections = {(0, 1): 0.1, (1, 2): -0.2, (2, 0): 0.05}
    connections.update({(j, i): -a for (i, j), a in list(connections.items())})
    couplings = {(0, 1): 1.0, (1, 2): 1.0, (2, 0): 1.0}
    densities = {0: 10.0, 1: 10.0, 2: 10.0}
    initial_total = sum(densities.values())
    for _ in range(50):
        fluxes = compute_coupling_flux(phases, connections, couplings)
        densities = step_node_densities(densities, fluxes, adjacency, 0.01)
    assert math.isclose(initial_total, sum(densities.values()), abs_tol=1e-12)
