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

    def grid_centre(self) -> int:
        return min(
            self.graph.nodes, key=lambda node: max(self.graph.dijkstra(node).values())
        ).value
