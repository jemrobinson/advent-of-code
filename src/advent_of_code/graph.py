import heapq
from collections import deque
from collections.abc import Callable, Iterable
from functools import lru_cache
from typing import Any, Protocol


class Node:
    def __init__(self, value: Any) -> None:  # noqa: ANN401
        self.value = value

    def key(self) -> Any:  # noqa: ANN401
        return self.value

    def heuristic(self, _: object) -> float:
        raise NotImplementedError

    def __eq__(self, other: object) -> bool:
        """Equality operator for comparing two Nodes."""
        if not isinstance(other, Node):
            return False
        return bool(self.value == other.value)

    def __hash__(self) -> int:
        """Define hash of the node."""
        return hash(self.key())

    def __lt__(self, other: object) -> bool:
        """Define less than operator for sorting."""
        if not isinstance(other, Node):
            raise NotImplementedError
        return bool(self.value < other.value)

    def __str__(self) -> str:
        """Define string representation of the node."""
        return f"Node({self.value})"


class GraphNode(Protocol):
    """Anything that can be a graph node: hashable and orderable for the heap."""

    def __hash__(self) -> int:
        """Hash the node so it can be used as a dict key."""
        ...

    def __lt__(self, other: Any, /) -> bool:  # noqa: ANN401
        """Order nodes so that heap ties can be broken."""
        ...


class Graph[N: GraphNode]:
    def __init__(self) -> None:
        self.graph: dict[N, dict[N, float]] = {}

    @property
    def nodes(self) -> Iterable[N]:
        return self.graph.keys()

    @property
    def size(self) -> int:
        return sum(1 for _ in self.graph)

    def __getitem__(self, node: N) -> dict[N, float]:
        """Return the edges for a node."""
        return self.graph[node]

    def add_edge(self, source: N, target: N, distance: float) -> None:
        if source not in self.graph:
            self.graph[source] = {}
        self.graph[source][target] = distance

    def add_edge_bidirectional(self, source: N, target: N, distance: float) -> None:
        self.add_edge(source, target, distance)
        self.add_edge(target, source, distance)

    def a_star(
        self, start: N, target: N, heuristic: Callable[[N], float]
    ) -> tuple[list[N], float]:
        """Implement the A* algorithm.

        Args:
            start: The starting node.
            target: The target node.
            heuristic: A function that takes a node and returns an estimate of the distance to the target

        Returns:
            A tuple of (list of nodes from start to target, total distance).

        """
        # Initialise the queue of nodes to visit
        # Priority is distance-from-start + estimated-distance-to-target
        queue = [(0.0, start)]
        heapq.heapify(queue)

        came_from: dict[N, N] = {start: start}
        distances: dict[N, float] = {start: 0}

        while queue:
            _, current = heapq.heappop(queue)
            if current == target:
                break

            for node, distance in self[current].items():
                candidate_distance = distances[current] + distance
                if node not in distances or candidate_distance < distances[node]:
                    distances[node] = candidate_distance
                    priority = candidate_distance + heuristic(node)
                    heapq.heappush(queue, (priority, node))
                    came_from[node] = current

        # Reconstruct the path
        path: list[N] = []
        if target in came_from:
            current = target
            while current and current != start:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()

        return (path, distances.get(target, float("inf")))

    def bfs(self, start: N) -> set[N]:
        """Return accessible nodes with breadth-first search (no queue priority)."""
        # Initialise the queue of nodes to visit
        queue = deque([start])

        # Initialise the set of visited nodes
        visited = set()

        # Iterate until the queue is exhausted
        while queue:
            current_node = queue.popleft()
            if current_node in visited:
                continue
            visited.add(current_node)
            queue += list(self[current_node].keys())

        # Return set of accessible nodes
        return visited

    def bron_kerbosch(
        self, r_nodes: set[N], p_nodes: set[N], x_nodes: set[N]
    ) -> list[set[N]]:
        """Implement the Bron-Kerbosch algorithm without pivot."""
        output = []
        if not p_nodes and not x_nodes:
            return [r_nodes]
        for node in list(p_nodes):
            neighbours = self.neighbours(node)
            output.extend(
                self.bron_kerbosch(
                    r_nodes.union({node}),
                    p_nodes.intersection(neighbours),
                    x_nodes.intersection(neighbours),
                )
            )
            p_nodes.remove(node)
            x_nodes.add(node)
        return output

    @lru_cache(None)  # noqa: B019
    def count_paths(self, start: N, end: N) -> int:
        """Implement depth-first search to count number of paths.

        Note that this assumes a directed acyclic graph.
        """
        n_paths = 0
        # If this node has no outgoing edges then the path ends here
        if start not in self.graph:
            return 0
        # Otherwise recursively check each outgoing edge
        for node in self[start]:
            if node == end:
                return 1
            n_paths += self.count_paths(node, end)
        return n_paths

    def dijkstra(self, start: N) -> dict[N, float]:
        """Implement Dijkstra's algorithm."""
        distances = {node: float("inf") for node in self.graph}
        distances[start] = 0

        # Initialise the queue of nodes to visit
        queue = [(0.0, start)]
        heapq.heapify(queue)

        # Initialise the set of visited nodes
        visited = set()

        # Iterate until the queue is exhausted
        while queue:
            current_distance, current_node = heapq.heappop(queue)
            if current_node in visited:
                continue
            visited.add(current_node)

            for node, distance in self[current_node].items():
                candidate_distance = current_distance + distance
                # If this is the shortest distance to this node then
                # - store the distance
                # - add this to the queue
                if candidate_distance < distances[node]:
                    distances[node] = candidate_distance
                    heapq.heappush(queue, (candidate_distance, node))

        # Return the distances to each node
        return distances

    def maximal_cliques(self) -> list[set[N]]:
        """Use Bron-Kerbosch to return all maximal cliques."""
        return self.bron_kerbosch(set(), set(self.nodes), set())

    def neighbours(self, node: N) -> set[N]:
        return set(self[node].keys())


class LazyGraph[N: GraphNode](Graph):
    """A graph that builds nodes and edges on demand."""

    def __init__(self, builder: Callable[[N], dict[N, float]]) -> None:
        super().__init__()
        self.builder = builder

    def __getitem__(self, node: N) -> dict[N, float]:
        """Return the edges for a node, building them if necessary."""
        if node not in self.graph:
            self.graph[node] = self.builder(node)
        return self.graph[node]
