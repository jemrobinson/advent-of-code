from itertools import product
from math import prod

from advent_of_code.data_loaders import load_file_as_blocks, load_lines_as_array
from advent_of_code.graph import Graph, LazyGraph
from advent_of_code.grid_location import GridLocation, direction_vectors
from advent_of_code.matrix import Matrix


class Robot:
    def __init__(
        self,
        start: GridLocation,
        region_graph: Graph[GridLocation],
        shelters: set[GridLocation],
    ) -> None:
        # Number each accessible location sequentially as a possible state
        locations = sorted(region_graph.bfs(start))
        state_from_location = {location: idx for idx, location in enumerate(locations)}
        self.start: int = state_from_location[start]
        # Precompute distance to the nearest shelter as {state: distance}
        shelter_locations = shelters & state_from_location.keys()
        distances_from_shelters = [
            region_graph.dijkstra(location) for location in shelter_locations
        ]
        self.shelter_distance: dict[int, int] = {
            state: int(
                min(distances[location] for distances in distances_from_shelters)
            )
            for state, location in enumerate(locations)
        }
        # Identify safe states
        self.safe_states: set[int] = {
            state_from_location[location] for location in shelter_locations
        }
        # Precompute moves as {state: {direction: new_state}}
        # We use the current state as the default for state_from_location.get(), as a
        # move into a wall leaves the robot in the same location.
        self.moves: dict[int, dict[int, int]] = {
            state: {
                direction: state_from_location.get(
                    locations[state] + direction_vector, state
                )
                for direction, direction_vector in enumerate(direction_vectors.values())
            }
            for state in range(len(locations))
        }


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

    def build_state_graph(
        self, robots: tuple[Robot, ...]
    ) -> LazyGraph[tuple[int, ...]]:
        # Building a full graph requires n_robot_states ^ n_robots nodes which is
        # infeasible for large mazes. Instead we lazily build the graph on-the-fly.
        def builder(state: tuple[int, ...]) -> dict[tuple[int, ...], float]:
            edges: dict[tuple[int, ...], float] = {}
            for direction in range(len(direction_vectors)):
                new_state = tuple(
                    robot.moves[robot_state][direction]
                    for robot, robot_state in zip(robots, state, strict=True)
                )
                edges[new_state] = 1
            return edges

        return LazyGraph[tuple[int, ...]](builder)

    def minimum_broadcast_instructions(self) -> int:
        return prod(self.single_region_broadcast(region) for region in self.regions)

    def minimum_instructions(self) -> int:
        return prod(self.single_region_per_robot(region) for region in self.regions)

    def single_region_per_robot(self, region: Matrix[str]) -> int:
        n_instructions = 0
        graph = self.build_graph(region)
        targets = region.find("S")
        for start in region.find("@"):
            distances = graph.dijkstra(start)
            n_instructions += int(
                min(distances[target] for target in targets if target in distances)
            )
        return n_instructions

    def single_region_broadcast(self, region: Matrix[str]) -> int:
        region_graph = self.build_graph(region)
        shelters = set(region.find("S"))
        robots = tuple(
            Robot(position, region_graph, shelters) for position in region.find("@")
        )
        initial_state = tuple(robot.start for robot in robots)
        target_states = set(product(*(robot.safe_states for robot in robots)))

        # Minimum remaining moves is the maximum distance to a shelter for any robot
        def min_remaining_moves(state: tuple[int, ...]) -> int:
            return max(
                robot.shelter_distance[robot_state]
                for robot, robot_state in zip(robots, state, strict=True)
            )

        # Use A* with the min_remaining_moves heuristic to find the shortest path
        robot_graph = self.build_state_graph(robots)
        return int(
            min(
                robot_graph.a_star(initial_state, target_state, min_remaining_moves)[1]
                for target_state in target_states
            )
        )
