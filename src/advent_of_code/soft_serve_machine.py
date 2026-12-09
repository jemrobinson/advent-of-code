from collections import deque
from collections.abc import Iterable
from typing import ClassVar

import numpy as np

from advent_of_code.data_loaders import load_file_as_array
from advent_of_code.disjoint_set import DisjointSet
from advent_of_code.grid_location import GridLocation
from advent_of_code.matrix import Matrix


class SoftServeMachine:
    NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8
    DIRECTIONS: ClassVar[dict[int, tuple[int, int]]] = {
        SOUTH: (1, 0),
        EAST: (0, 1),
        NORTH: (-1, 0),
        WEST: (0, -1),
    }
    SHAPES: ClassVar[dict[str, int]] = {
        "|": NORTH + SOUTH,
        "-": EAST + WEST,
        "F": SOUTH + EAST,
        "7": SOUTH + WEST,
        "L": NORTH + EAST,
        "J": NORTH + WEST,
    }
    OPPOSITE: ClassVar[dict[int, int]] = {
        NORTH: SOUTH,
        SOUTH: NORTH,
        EAST: WEST,
        WEST: EAST,
    }
    COSTS: ClassVar[dict[int, int]] = {
        SHAPES["|"]: 2,
        SHAPES["-"]: 3,
        SHAPES["F"]: 5,
        SHAPES["7"]: 7,
        SHAPES["L"]: 11,
        SHAPES["J"]: 13,
    }

    def __init__(self, filename: str) -> None:
        self.board = Matrix[str](
            np.pad(load_file_as_array(filename), 1, constant_values="#")
        )
        self.allowed = {
            location: self.allowed_values(self.board.get(location))
            for location in self.board.locations()
        }
        self.traces = [loc for loc, shapes in self.allowed.items() if shapes != {0}]

    def allowed_values(self, char: str) -> set[int]:
        if char in self.SHAPES:
            return {self.SHAPES[char]}
        if char == "#":
            return {0}
        if char == ".":
            return set(self.SHAPES.values())
        msg = f"Unknown character {char} in board"
        raise ValueError(msg)

    def board_cost(self) -> int:
        cost = 0
        for cell in self.board.locations():
            if len(self.allowed[cell]) == 1:
                shape_value = next(iter(self.allowed[cell]))
                if shape_value in self.COSTS:
                    y, x = cell.pos_0 - 1, cell.pos_1 - 1
                    cost += self.COSTS[shape_value] * (1 + 1000 * x + y)
        return cost

    def printing_time_unambiguous(self) -> int:
        self.resolve_unambiguous(self.board.locations())
        return self.board_cost()

    def printing_time_full(self) -> int:
        self.resolve_unambiguous(self.board.locations())
        while queue := self.reject_loops():
            self.resolve_unambiguous(queue)
        if any(len(shapes) != 1 for shapes in self.allowed.values()):
            msg = "Could not deduce the shape of every trace"
            raise ValueError(msg)
        return self.board_cost()

    def reject_loops(self) -> list[GridLocation]:
        # Identify connected segments of traces
        segments = DisjointSet(self.traces)
        for uncertain in self.traces:
            for direction, offset in self.DIRECTIONS.items():
                if all(shape & direction for shape in self.allowed[uncertain]):
                    segments.union(uncertain, uncertain + GridLocation(offset))
        queue: list[GridLocation] = []
        # Iterate over traces that have more than one possible shape
        for uncertain in [cell for cell in self.traces if len(self.allowed[cell]) > 1]:
            for shape in list(self.allowed[uncertain]):
                # Find the two segments this shape would connect the cell to
                first, second = (
                    segments.find(uncertain + GridLocation(offset))
                    for direction, offset in self.DIRECTIONS.items()
                    if shape & direction
                )
                # If the connection joins the same segment then it is invalid. We ignore
                # the case where the loop is the entire trace, since this will be found
                # during the next iteration of resolve_unambiguous.
                if first == second:
                    self.allowed[uncertain].discard(shape)
                    queue.extend([uncertain, *uncertain.neighbours(cardinal_only=True)])
        return queue

    def resolve_unambiguous(self, cells: Iterable[GridLocation]) -> None:
        queue = deque(cells)
        # Iterate over cells until no more changes are made
        while queue:
            cell = queue.popleft()
            compatible = set(self.allowed[cell])
            neighbours = []
            for direction, offset in self.DIRECTIONS.items():
                neighbour = cell + GridLocation(offset)
                if not self.board.contains(neighbour):
                    continue
                neighbours.append(neighbour)
                # Can the neighbour connect back towards this cell? True/False or both
                connects_back = {
                    bool(shape & self.OPPOSITE[direction])
                    for shape in self.allowed[neighbour]
                }
                # Keep only cell shapes whose connection towards the neighbour matches
                compatible = {
                    shape
                    for shape in compatible
                    if bool(shape & direction) in connects_back
                }
            if compatible != self.allowed[cell]:
                if not compatible:
                    msg = f"No valid shape left at {cell}"
                    raise ValueError(msg)
                self.allowed[cell] = compatible
                queue.extend(neighbours)
