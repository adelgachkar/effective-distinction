"""Undirected relational graph and simple-cycle enumeration."""
from __future__ import annotations
from collections.abc import Iterable
from typing import Hashable

Node = Hashable
Edge = tuple[Node, Node]


class RelationalGraph:
    """Lightweight undirected graph used to identify candidate cycles."""
    def __init__(self, edges: Iterable[Edge] | None = None) -> None:
        self.adjacency: dict[Node, list[Node]] = {}
        if edges is not None:
            for u, v in edges:
                self.add_edge(u, v)

    def add_node(self, node: Node) -> None:
        """Add a node if it is not already present."""
        self.adjacency.setdefault(node, [])

    def add_edge(self, u: Node, v: Node) -> None:
        """Add an undirected edge; repeated additions are harmless."""
        if u == v:
            raise ValueError("Self-loops are not allowed.")
        self.add_node(u)
        self.add_node(v)
        if v not in self.adjacency[u]:
            self.adjacency[u].append(v)
        if u not in self.adjacency[v]:
            self.adjacency[v].append(u)

    @property
    def nodes(self) -> list[Node]:
        """Return nodes in insertion order."""
        return list(self.adjacency)

    def neighbors(self, node: Node) -> list[Node]:
        """Return a copy of a node's neighbors (or an empty list)."""
        return list(self.adjacency.get(node, ()))

    def find_simple_cycles(self, max_length: int = 4) -> list[tuple[Node, ...]]:
        """Enumerate unique simple cycles of length 3..``max_length``.

        Each cycle is returned without repeating its first node. Rotations and
        reverse traversals are treated as the same undirected cycle.
        """
        if max_length < 3:
            return []
        nodes = self.nodes
        order = {node: index for index, node in enumerate(nodes)}
        found: dict[tuple[int, ...], tuple[Node, ...]] = {}

        def canonical(path: list[Node]) -> tuple[int, ...]:
            ids = [order[node] for node in path]
            rotations = []
            for seq in (ids, list(reversed(ids))):
                rotations.extend(tuple(seq[k:] + seq[:k]) for k in range(len(seq)))
            return min(rotations)

        for start in nodes:
            def visit(path: list[Node]) -> None:
                current = path[-1]
                for nxt in self.adjacency[current]:
                    if nxt == start and len(path) >= 3:
                        key = canonical(path)
                        found.setdefault(key, tuple(path))
                    elif nxt not in path and len(path) < max_length:
                        visit(path + [nxt])
            visit([start])
        return list(found.values())
