"""Core API for the Effective Distinction computational scaffold."""
from .invariants import angle_difference, link_invariant, loop_holonomy, transformed_fields, wrap_angle
from .dynamics import compute_coupling_flux, step_node_densities
from .graph import RelationalGraph
from .analysis import compute_network_holonomies, effective_curvature_scalar, total_strain_energy

__all__ = [
    "angle_difference", "link_invariant", "loop_holonomy", "transformed_fields", "wrap_angle",
    "compute_coupling_flux", "step_node_densities", "RelationalGraph",
    "compute_network_holonomies", "effective_curvature_scalar", "total_strain_energy",
]
__version__ = "0.1.1"
