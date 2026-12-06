from advent_of_code.data_loaders import load_file_as_lines
from advent_of_code.graph import Graph, Node


class ControlTower:
    def __init__(self, filename: str) -> None:
        self.graph = Graph()
        for line in load_file_as_lines(filename):
            first, others = line.strip().split("-")
            for second in others.split(","):
                # Double up node-edges as the graph is directed
                self.graph.add_edge(Node(int(first)), Node(int(second)), 1)
                self.graph.add_edge(Node(int(second)), Node(int(first)), 1)
        self.distance_cache: dict[tuple[Node, Node], int] = {}
        self.known_positions: dict[Node, tuple[int, int]] = {}

    def distance(self, node_1: Node, node_2: Node) -> int:
        if (node_1, node_2) not in self.distance_cache:
            for node, distance in self.graph.dijkstra(node_1).items():
                self.distance_cache[(node_1, node)] = int(distance)
                self.distance_cache[(node, node_1)] = int(distance)
        return self.distance_cache[(node_1, node_2)]

    def find_coordinates(
        self,
        node_id: int,
        node_1: tuple[int, int],
        node_2: tuple[int, int],
        node_3: tuple[int, int],
    ) -> tuple[int, int]:
        n_target = next(node for node in self.graph.nodes if node.value == node_id)
        n_1, n_2, n_3 = (
            node
            for value in (1, 2, 3)
            for node in self.graph.nodes
            if node.value == value
        )
        self.known_positions[n_1] = node_1
        self.known_positions[n_2] = node_2
        self.known_positions[n_3] = node_3
        max_grid_size = int(
            round(self.graph.size**0.5) + max(*node_1, *node_2, *node_3)
        )
        while True:
            self.update_positions(max_grid_size)
            if n_target in self.known_positions:
                return self.known_positions[n_target]

    def grid_centre(self) -> int:
        return min(
            self.graph.nodes, key=lambda node: max(self.graph.dijkstra(node).values())
        ).value

    def update_positions(self, max_grid_size: int) -> None:
        for node in self.graph.nodes:
            if node in self.known_positions:
                continue
            # Find all positions that match known distances to all known nodes
            matches = [
                (pos_0, pos_1)
                for pos_0 in range(max_grid_size + 1)
                for pos_1 in range(max_grid_size + 1)
                if all(
                    abs(pos_0 - self.known_positions[other_node][0])
                    + abs(pos_1 - self.known_positions[other_node][1])
                    == self.distance(node, other_node)
                    for other_node in self.known_positions
                )
            ]
            # If there's exactly one match, then the position is now known
            if len(matches) == 1:
                self.known_positions[node] = matches[0]
