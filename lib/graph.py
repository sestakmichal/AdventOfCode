from collections import defaultdict
from collections.abc import Hashable
from typing import Any


class BidirectionalGraph:
  def __init__(self):
    self.adj: defaultdict[Any, set[Any]] = defaultdict(set)

  def add_edge(self, u: Hashable, v: Hashable) -> None:
    """Adds a two-way connection between node u and node v."""
    self.adj[u].add(v)
    self.adj[v].add(u)

  def remove_edge(self, u: Hashable, v: Hashable) -> None:
    """Removes the two-way connection if it exists."""
    self.adj[u].discard(v)
    self.adj[v].discard(u)

  def get_neighbors(self, u: Hashable) -> set[Any]:
    """Returns all nodes connected to u."""
    return self.adj.get(u, set())

  def are_connected(self, u: Hashable, v: Hashable) -> bool:
    """Checks if u and v are directly connected."""
    return v in self.adj[u]

  def find_min_max_nodes(self) -> tuple[Any, Any]:
    """Returns the lowest and highest node values in the graph."""
    if not self.adj:
      raise ValueError("Graph is empty")
    return min(self.adj), max(self.adj)

  def __str__(self) -> str:
    return "\n".join(
        f"{node}: {list(neighbors)}" for node, neighbors in self.adj.items()
    )