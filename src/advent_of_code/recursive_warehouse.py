from dataclasses import dataclass
from functools import cached_property
from itertools import batched, product

from advent_of_code.data_loaders import load_file_as_blocks, load_lines_as_array
from advent_of_code.graph import Graph, GraphNode
from advent_of_code.grid_location import GridLocation
from advent_of_code.matrix import Matrix


@dataclass(frozen=True, order=True)
class DoorPosition:
    # Which side of a room the door is on: N, E, S or W
    side: str
    # Offset along that side in terms of row/column coordinate
    offset: int


@dataclass(frozen=True, order=True)
class ChildRoomDoor:
    # Grid location within a parent room
    location: GridLocation
    # Door position inside the child room
    position: DoorPosition


@dataclass(frozen=True)
class RoomSummary:
    # Distances from door i to door j if they are connected
    distances: dict[tuple[DoorPosition, DoorPosition], int]
    # Size of the room in terms of row/column coordinates
    size: int

    @cached_property
    def doors(self) -> set[DoorPosition]:
        return {door for door, _ in self.distances}


# Simplest room building blocks: an empty cell has 0-distance doors on each side
BASE_ROOMS = {
    ".": RoomSummary(
        {
            (DoorPosition(a, 0), DoorPosition(b, 0)): 0
            for a, b in product("NESW", repeat=2)
            if a != b
        },
        size=1,
    ),
    "#": RoomSummary({}, size=1),
}

# Given direction vector between rooms, get the touching faces of the two rooms
MATCHED_SIDES = {
    (-1, 0): ("N", "S"),
    (0, 1): ("E", "W"),
    (1, 0): ("S", "N"),
    (0, -1): ("W", "E"),
}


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
        for door_i, start_node in doors.items():
            dist = graph.dijkstra(start_node)
            for door_j, end_node in doors.items():
                # Two doors can share a node (a corner cell), giving a distance of 0
                if door_i != door_j and dist[end_node] < float("inf"):
                    distances[(door_i, door_j)] = int(dist[end_node])
        return distances

    @staticmethod
    def find_edge_offsets(location: GridLocation, max_idx: int) -> dict[str, int]:
        """Offset index along each edge of a room that this location touches."""
        r, c = location.pos_0, location.pos_1
        on_edge = {"N": r == 0, "E": c == max_idx, "S": r == max_idx, "W": c == 0}
        # Offset along the edge: column for N/S, row for E/W
        return {
            side: (c if side in "NS" else r) for side, edge in on_edge.items() if edge
        }

    def expand(
        self, template: Matrix[str], children: dict[str, RoomSummary]
    ) -> RoomSummary:
        """Expand a room template given a dictionary of child summaries."""
        graph = Graph[ChildRoomDoor]()
        external_door_nodes: dict[DoorPosition, ChildRoomDoor] = {}
        max_idx = template.shape[0] - 1
        child_size = next(iter(children.values())).size
        for location in template.locations():
            child_room = children[template.get(location)]
            # Add paths inside this child
            for (door_i, door_j), distance in child_room.distances.items():
                graph.add_edge(
                    ChildRoomDoor(location, door_i),
                    ChildRoomDoor(location, door_j),
                    distance,
                )
            # Connect to each neighbouring child with a facing door at the same offset
            for direction, (child_side, other_side) in MATCHED_SIDES.items():
                neighbour_location = location + GridLocation(direction)
                if not template.contains(neighbour_location):
                    continue
                other_doors = children[template.get(neighbour_location)].doors
                for door in child_room.doors:
                    if (
                        door.side == child_side
                        and DoorPosition(other_side, door.offset) in other_doors
                    ):
                        graph.add_edge(
                            ChildRoomDoor(location, door),
                            ChildRoomDoor(
                                neighbour_location,
                                DoorPosition(other_side, door.offset),
                            ),
                            1,
                        )
            # If this child is on the edge of the parent, then its external doors become
            # doors of the parent with the same side and appropriate offset.
            external_edges = self.find_edge_offsets(location, max_idx)
            for door in child_room.doors:
                if door.side in external_edges:
                    external_door_nodes[
                        DoorPosition(
                            door.side,
                            external_edges[door.side] * child_size + door.offset,
                        )
                    ] = ChildRoomDoor(location, door)

        # Shortest paths between external doors
        return RoomSummary(
            distances=self.door_distances(graph, external_door_nodes),
            size=(max_idx + 1) * child_size,
        )


class RecursiveWarehouse:
    def __init__(self, filename: str) -> None:
        self.blueprints = {
            room_details[0].strip().split('"')[1]: RoomTemplate(
                template=room_details[1].split(),
                mundane=room_details[2].split(),
            )
            for room_details in batched(load_file_as_blocks(filename), 3)
        }

    def deploy_recursive(self, n_expansions: int) -> dict[str, RoomSummary]:
        rooms = {
            name: room.expand(room.mundane, BASE_ROOMS)
            for name, room in self.blueprints.items()
        }
        for _ in range(n_expansions + 1):
            rooms = {
                name: room.expand(room.template, rooms)
                for name, room in self.blueprints.items()
            }
        return rooms

    def fewest_steps(self, n_expansions: int, start: str = "T") -> int:
        rooms = self.deploy_recursive(n_expansions)
        layout = rooms[start]
        # Shortest path from any W door to any E door
        return min(
            distance
            for (door_i, door_j), distance in layout.distances.items()
            if door_i.side == "W" and door_j.side == "E"
        )
