from math import prod

from advent_of_code.data_loaders import load_file_as_blocks, load_lines_as_array
from advent_of_code.graph import Graph
from advent_of_code.grid_location import GridLocation
from advent_of_code.matrix import Matrix


class CrystalMaze:
    def __init__(self, filename: str) -> None:
        self.regions = [
            Matrix[str](load_lines_as_array(block.split("\n")))
            for block in load_file_as_blocks(filename)
        ]

    def build_graph(self, matrix: Matrix[str]) -> Graph[GridLocation]:
        graph = Graph[GridLocation]()
        for location in matrix.locations():
            if matrix.get(location) == "#":
                continue
            for neighbour in matrix.neighbours(location, cardinal_only=True):
                if matrix.get(neighbour) != "#":
                    graph.add_edge(location, neighbour, 1)
        return graph

    def minimum_instructions(self) -> int:
        return prod(self.single_region_minimum(region) for region in self.regions)

    def single_region_minimum(self, region: Matrix[str]) -> int:
        n_instructions = 0
        graph = self.build_graph(region)
        targets = region.find("S")
        for start in region.find("@"):
            distances = graph.dijkstra(start)
            n_instructions += int(
                min(distances[target] for target in targets if target in distances)
            )
        return n_instructions
