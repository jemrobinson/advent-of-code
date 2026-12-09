from bisect import bisect_left

from advent_of_code.data_loaders import load_file_as_lines
from advent_of_code.graph import Graph
from advent_of_code.grid_location import GridLocation


class PushdownMaze:
    def __init__(self, filename: str, coordinate_max: int) -> None:
        self.blocks = [
            GridLocation(line.split(",")) for line in load_file_as_lines(filename)
        ]
        self.size = coordinate_max
        self.start_node = GridLocation((0, 0))
        self.end_node = GridLocation((coordinate_max, coordinate_max))

    def build_graph(self, n_blocks: int) -> Graph[GridLocation]:
        graph = Graph[GridLocation]()
        blocks = set(self.blocks[:n_blocks])
        for iy in range(self.size + 1):
            for ix in range(self.size + 1):
                node = GridLocation((iy, ix))
                for neighbour in node.neighbours(cardinal_only=True):
                    if neighbour not in blocks and neighbour.in_bounds(
                        self.size, self.size
                    ):
                        graph.add_edge(node, neighbour, 1)
        return graph

    def first_blocked_path(self) -> tuple[int, int]:
        max_n_blocks = len(self.blocks)
        return self.blocks[
            bisect_left(
                range(max_n_blocks),
                True,  # noqa: FBT003
                key=self.path_blocked,
            )
            - 1
        ].as_tuple()

    def path_blocked(self, n_blocks: int) -> bool:
        graph = self.build_graph(n_blocks)
        return self.end_node not in graph.bfs(self.start_node)

    def shortest_path(self, n_blocks: int) -> int:
        # Note that int("inf") will cause an OverflowError
        graph = self.build_graph(n_blocks)
        return int(graph.dijkstra(self.start_node).get(self.end_node, float("inf")))
