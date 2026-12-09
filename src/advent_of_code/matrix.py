from collections.abc import Generator
from typing import cast

import numpy as np

from advent_of_code.grid_location import GridLocation


class Matrix[T: (int, str)]:
    """2D grid of values backed by a numpy array."""

    def __init__(self, array: np.ndarray) -> None:
        self.array = array

    @property
    def shape(self) -> tuple[int, int]:
        return self.array.shape

    @property
    def size(self) -> int:
        return self.shape[0] * self.shape[1]

    def __str__(self) -> str:
        """Define string representation of the matrix."""
        output = ""
        for iy in range(self.array.shape[0]):
            line = ""
            for ix in range(self.array.shape[1]):
                line += self.array[iy, ix]
            output += line + "\n"
        return output

    def bounds(self) -> tuple[int, int]:
        return (int(self.array.shape[0] - 1), int(self.array.shape[1] - 1))

    def contains(self, location: GridLocation) -> bool:
        valid_0 = bool(0 <= location.pos_0 < self.array.shape[0])
        valid_1 = bool(0 <= location.pos_1 < self.array.shape[1])
        return valid_0 and valid_1

    def find(self, value: T) -> list[GridLocation]:
        return [
            GridLocation(loc)
            for loc in zip(*np.where(self.array == value), strict=False)
        ]

    def get(self, location: GridLocation) -> T:
        return cast("T", self.array[location.as_tuple()].item())

    def locations(self) -> Generator[GridLocation, None, None]:
        for location in np.ndindex(self.array.shape):
            yield GridLocation(location)

    def neighbours(
        self, location: GridLocation, *, diagonal: bool
    ) -> list[GridLocation]:
        """Return the neighbours of location that are inside the matrix."""
        candidates = (
            location.neighbours_all() if diagonal else location.neighbours_cardinal()
        )
        return [neighbour for neighbour in candidates if self.contains(neighbour)]

    def set(self, location: GridLocation, value: T) -> None:
        self.array[location.as_tuple()] = value
