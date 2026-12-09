from advent_of_code.data_loaders import load_file_as_array
from advent_of_code.graph import Graph
from advent_of_code.grid_location import GridLocation
from advent_of_code.matrix import Matrix


class RaceConditionMaze:
    def __init__(self, filename: str) -> None:
        self.array = Matrix[str](load_file_as_array(filename))
        self.start_node = self.array.find("S")[0]
        self.end_node = self.array.find("E")[0]
        self.graph = self.build_graph()

    def build_graph(self) -> Graph[GridLocation]:
        graph = Graph[GridLocation]()
        for location in self.array.locations():
            for neighbour in location.neighbours(cardinal_only=True):
                if self.array.contains(neighbour) and self.array.get(neighbour) != "#":
                    graph.add_edge(location, neighbour, 1)
        return graph

    def n_cheats(self, n_picoseconds_disabled: int, minimum_time_saved: int) -> int:
        distances = self.finite_node_distances()
        n_cheats = 0
        for node_1, d_from_start_1 in distances.items():
            for node_2, d_from_start_2 in distances.items():
                d_nodes = node_1.manhattan(node_2)
                if d_nodes <= n_picoseconds_disabled:  # noqa: SIM102
                    if d_from_start_2 - d_from_start_1 - d_nodes >= minimum_time_saved:
                        n_cheats += 1
        return n_cheats

    def finite_node_distances(self) -> dict[GridLocation, int]:
        return {
            k: int(v)
            for k, v in self.graph.dijkstra(self.start_node).items()
            if v != float("inf")
        }
