from collections import deque
from typing import ClassVar

import numpy as np

from advent_of_code.data_loaders import load_file_as_array
from advent_of_code.grid_location import GridLocation
from advent_of_code.matrix import StrMatrix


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
        self.board = StrMatrix(
            np.pad(load_file_as_array(filename), 1, constant_values="#")
        )
        self.allowed = {
            location: self.allowed_values(self.board.get(location))
            for location in self.board.locations()
        }

    def allowed_values(self, char: str) -> set[int]:
        if char in self.SHAPES:
            return {self.SHAPES[char]}
        if char == "#":
            return {0}
        if char == ".":
            return set(self.SHAPES.values())
        msg = f"Unknown character {char} in board"
        raise ValueError(msg)

    def printing_time(self) -> int:
        queue = deque(cell for cell in self.board.locations())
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
        # Calculate the total cost of the board
        cost = 0
        for cell in self.board.locations():
            if len(self.allowed[cell]) == 1:
                shape_value = next(iter(self.allowed[cell]))
                if shape_value in self.COSTS:
                    y, x = cell.pos_0 - 1, cell.pos_1 - 1
                    cost += self.COSTS[shape_value] * (1 + 1000 * x + y)
        return cost
