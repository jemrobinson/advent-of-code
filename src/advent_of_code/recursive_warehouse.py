from dataclasses import dataclass
from itertools import batched

from advent_of_code.data_loaders import load_file_as_blocks, load_lines_as_array
from advent_of_code.graph import Graph, GraphNode
from advent_of_code.grid_location import GridLocation
from advent_of_code.matrix import Matrix

# (side, offset): side is one of N, E, S, W; offset is the column (N/S) or row (E/W) coordinate
type DoorPosition = tuple[str, int]

# Given direction vector between rooms, get the touching faces of the two rooms
MATCHED_SIDES = {
    (-1, 0): ("N", "S"),
    (0, 1): ("E", "W"),
    (1, 0): ("S", "N"),
    (0, -1): ("W", "E"),
}


@dataclass(frozen=True, order=True)
class ChildRoom:
    # Grid location within a parent room
    location: GridLocation
    # Which side of the child room the door is on: N, E, S or W
    side: str
    # Offset along that side in terms of row/column coordinate
    offset: int


@dataclass(frozen=True)
class RoomSummary:
    # Distances from door i to door j if they are connected
    distances: dict[tuple[DoorPosition, DoorPosition], int]
    # Size of the room in terms of row/column coordinates
    size: int

    @property
    def doors(self) -> set[DoorPosition]:
        return {door for door, _ in self.distances}


class RoomTemplate:
    def __init__(self, template: list[str], mundane: list[str]) -> None:
        self.template = Matrix[str](load_lines_as_array(template))
        self.mundane = Matrix[str](load_lines_as_array(mundane))

    @staticmethod
    def door_distances[N: GraphNode](
        graph: Graph[N], doors: dict[DoorPosition, N]
    ) -> dict[tuple[DoorPosition, DoorPosition], int]:
        """Shortest distances between each pair of doors, given the graph node of each door."""
        distances = {}
        for door_i, start in doors.items():
            dist = graph.dijkstra(start)
            for door_j, end in doors.items():
                # Two doors can share a node (a corner cell), giving a distance of 0
                if door_i != door_j and dist.get(end, float("inf")) < float("inf"):
                    distances[(door_i, door_j)] = int(dist[end])
        return distances

    @staticmethod
    def door_positions(location: GridLocation, max_idx: int) -> list[DoorPosition]:
        """Positions of a boundary cell along each edge it touches (two for a corner)."""
        r, c = location.pos_0, location.pos_1
        on_edge = {"N": r == 0, "E": c == max_idx, "S": r == max_idx, "W": c == 0}
        # Offset along the edge: column for N/S, row for E/W
        return [
            (side, c if side in "NS" else r) for side, edge in on_edge.items() if edge
        ]

    def expand(self, children: dict[str, RoomSummary]) -> RoomSummary:
        """Level k+1: combine the level-k summaries following self.template."""
        graph = Graph[ChildRoom]()
        external_door_nodes: dict[DoorPosition, ChildRoom] = {}
        max_idx = self.template.shape[0] - 1
        child_size = next(iter(children.values())).size
        for location in self.template.locations():
            this_room = children[self.template.get(location)]
            # Add paths inside this child
            for (door_i, door_j), distance in this_room.distances.items():
                graph.add_edge(
                    ChildRoom(location, *door_i), ChildRoom(location, *door_j), distance
                )
            # Add a single step to each neighbouring child with a facing door at the same offset
            for neighbour_location in self.template.neighbours(
                location, cardinal_only=True
            ):
                this_side, opposite_side = MATCHED_SIDES[
                    (neighbour_location - location).as_tuple()
                ]
                other_doors = children[self.template.get(neighbour_location)].doors
                for side, offset in this_room.doors:
                    if side == this_side and (opposite_side, offset) in other_doors:
                        graph.add_edge(
                            ChildRoom(location, side, offset),
                            ChildRoom(neighbour_location, opposite_side, offset),
                            1,
                        )
            # If this child is on the edge of the parent, then its external doors become
            # doors of the parent
            for edge_side, child_index in self.door_positions(location, max_idx):
                for side, offset in this_room.doors:
                    if side == edge_side:
                        external_door_nodes[
                            (side, child_index * child_size + offset)
                        ] = ChildRoom(location, side, offset)

        # Shortest paths between external doors
        distances = self.door_distances(graph, external_door_nodes)
        return RoomSummary(distances=distances, size=(max_idx + 1) * child_size)

    def summarise_mundane(self) -> RoomSummary:
        graph = Graph[GridLocation]()
        for location in self.mundane.locations():
            if self.mundane.get(location) == "#":
                continue
            for neighbour in self.mundane.neighbours(location, cardinal_only=True):
                if self.mundane.get(neighbour) != "#":
                    graph.add_edge_bidirectional(location, neighbour, 1)

        # Find doors: an open boundary cell is one door per edge it touches
        side_length = self.mundane.shape[0]
        external_door_nodes: dict[DoorPosition, GridLocation] = {
            position: location
            for location in graph.nodes
            for position in self.door_positions(location, side_length - 1)
        }

        # Shortest paths between external doors
        distances = self.door_distances(graph, external_door_nodes)
        return RoomSummary(distances=distances, size=side_length)


class RecursiveWarehouse:
    def __init__(self, filename: str) -> None:
        self.templates: dict[str, list[str]] = {}
        self.mundane: dict[str, list[str]] = {}
        self.blueprints = {
            room_details[0].strip().split('"')[1]: RoomTemplate(
                template=room_details[1].split(),
                mundane=room_details[2].split(),
            )
            for room_details in batched(load_file_as_blocks(filename), 3)
        }

    def deploy(self, n_expansions: int) -> dict[str, RoomSummary]:
        rooms = {
            name: room.summarise_mundane() for name, room in self.blueprints.items()
        }
        for _ in range(n_expansions + 1):
            rooms = {name: room.expand(rooms) for name, room in self.blueprints.items()}
        return rooms

    def fewest_steps(self, n_expansions: int, start: str = "T") -> int:
        rooms = self.deploy(n_expansions)
        layout = rooms[start]
        # Shortest path from any W door to any E door
        return min(
            d
            for ((side_i, _), (side_j, _)), d in layout.distances.items()
            if side_i == "W" and side_j == "E"
        )
