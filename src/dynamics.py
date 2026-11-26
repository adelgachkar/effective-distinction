"""Validated edge fluxes and discrete node continuity updates."""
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
_TOL = 1e-12

def _finite(value, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    value = float(value)
    if not math.isfinite(value): raise ValueError(f"{name} must be finite.")
    return value

def _edge(edge):
    if not isinstance(edge, tuple) or len(edge) != 2: raise TypeError("Edge keys must be 2-tuples.")
    if edge[0] == edge[1]: raise ValueError("Self-loop edges are not allowed.")
    return edge

def _check_reverse_duplicates(mapping, label):
    seen=set()
    for raw in mapping:
        e=_edge(raw); key=frozenset(e)
        if key in seen: raise ValueError(f"Duplicate undirected {label} edge: {e!r}.")
        seen.add(key)

def compute_coupling_flux(phases: PhaseMap, connections: ConnectionMap, couplings: CouplingMap) -> dict[Edge,float]:
    """Return oriented ``I_ij=-K_ij sin(Theta_ij)`` for each stored edge ``(i, j)``.

    Sign convention (matches :func:`step_node_densities`): with the oriented
    flux ``I_ij`` stored for edge ``(i, j)``, the source endpoint ``i`` loses
    ``dt * I_ij`` and the target endpoint ``j`` receives the inflow
    ``+dt * I_ij``. Equivalently, in terms of the outward current of ``i``,
    ``rho_j' = rho_j + dt * I_ij``. Reversing the stored orientation
    ``(j, i)`` flips the sign of the current (``I_ji = -I_ij``) whenever the
    connection is antisymmetric, so the physical update is orientation
    independent.
    """
    p={n:_finite(v,f"phase[{n!r}]") for n,v in phases.items()}
    c={_edge(e):_finite(v,f"connection[{e!r}]") for e,v in connections.items()}
    k={_edge(e):_finite(v,f"coupling[{e!r}]") for e,v in couplings.items()}
    for e in c:
        rev=(e[1],e[0])
        if rev in c and not math.isclose(c[e],-c[rev],rel_tol=_TOL,abs_tol=_TOL):
            raise ValueError(f"Reverse connections must be antisymmetric: {e!r}.")
    _check_reverse_duplicates(k,"coupling")
    result={}
    for (i,j), strength in k.items():
        if i not in p or j not in p: raise KeyError(f"Missing phase for edge {(i,j)!r}.")
        if (i,j) in c: a=c[(i,j)]
        elif (j,i) in c: a=-c[(j,i)]
        else: raise KeyError(f"Missing connection for edge {(i,j)!r}.")
        result[(i,j)]=-strength*math.sin(link_invariant(p[i],p[j],a))
    return result

def step_node_densities(densities: DensityMap, fluxes: Mapping[Edge,float], adjacency: Mapping[Node,list[Node]], dt: float) -> dict[Node,float]:
    """Explicit Euler continuity update; adjacency must be symmetric and loop-free.

    Each flux key stores one orientation. Its start loses ``dt*I`` and its
    end gains ``dt*I``. Density-only isolated nodes are retained.

    Pre-conditions:
        * Positivity is **not** automatically guaranteed by explicit Euler.
          The caller must choose a timestep ``dt`` satisfying a stability /
          CFL-type constraint (roughly ``dt`` small enough that no node can
          lose more density in one step than it holds, e.g. bounded by the
          outgoing flux magnitude relative to ``rho``); otherwise a node may
          become zero or negative.
        * ``adjacency`` must be symmetric and loop-free, and every flux edge
          must appear in it in both directions.
        * Internal boundaries must be closed: every flux crossing a boundary
          must be recorded in ``fluxes``. Unrecorded boundary fluxes would
          break conservation and invalidate the positivity argument.

    Raises:
        ValueError: for non-positive/non-finite ``dt``, duplicate or
            self-loop adjacency, or asymmetric adjacency.
        KeyError: when a flux edge is absent from the adjacency.
    """
    dt=_finite(dt,"dt")
    if dt<=0: raise ValueError("dt must be positive.")
    rho={n:_finite(v,f"density[{n!r}]") for n,v in densities.items()}
    f={_edge(e):_finite(v,f"flux[{e!r}]") for e,v in fluxes.items()}
    _check_reverse_duplicates(f,"flux")
    adj={n:list(ns) for n,ns in adjacency.items()}
    for n,ns in adj.items():
        if len(ns)!=len(set(ns)): raise ValueError("Adjacency must not contain duplicate neighbors.")
        if n in ns: raise ValueError("Adjacency must not contain self-loops.")
        for m in ns:
            if m not in adj or n not in adj[m]: raise ValueError("Adjacency must be symmetric.")
    for i,j in f:
        if i not in adj or j not in adj or j not in adj[i]: raise KeyError(f"Flux edge {(i,j)!r} is absent from adjacency.")
    out=dict(rho)
    for n,ns in adj.items(): out.setdefault(n,rho.get(n,0.0))
    for (i,j),current in f.items():
        out[i]=out.get(i,0.0)-dt*current
        out[j]=out.get(j,0.0)+dt*current
    return out
