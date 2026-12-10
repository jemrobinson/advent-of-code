from collections.abc import Sequence


class GridLocation:
    """Location in a rectangular grid.

    Co-ordinates:
    - (0,0) in the north-west corner.
    - Increasing pos_0 moves south
    - Increasing pos_1 moves east
    """

    __slots__ = ("pos_0", "pos_1")  # reserve memory for the two attributes

    def __init__(self, location: Sequence[float | int | str]) -> None:
        self.pos_0 = int(location[0])
        self.pos_1 = int(location[1])

    def __add__(self, other: "GridLocation") -> "GridLocation":
        """Add another GridLocation to this one."""
        return GridLocation([self.pos_0 + other.pos_0, self.pos_1 + other.pos_1])

    def __eq__(self, other: object) -> bool:
        """Equality operator for comparing two GridLocations."""
        if not isinstance(other, GridLocation):
            return False
        return self.pos_0 == other.pos_0 and self.pos_1 == other.pos_1

    def __lt__(self, other: object) -> bool:
        """Less than operator for sorting."""
        if not isinstance(other, GridLocation):
            raise NotImplementedError
        if self.pos_0 != other.pos_0:
            return self.pos_0 < other.pos_0
        return self.pos_1 < other.pos_1

    def __hash__(self) -> int:
        """Define hash of the location."""
        return hash((self.pos_0, self.pos_1))

    def __mul__(self, other: object) -> "GridLocation":
        """Multiply the location by an integer scalar."""
        return self.__rmul__(other)

    def __rmul__(self, other: object) -> "GridLocation":
        """Multiply the location by an integer scalar."""
        if not isinstance(other, int):
            raise NotImplementedError
        return GridLocation([self.pos_0 * other, self.pos_1 * other])

    def __str__(self) -> str:
        """Define string representation of the location."""
        return f"GridLocation({self.pos_0}, {self.pos_1})"

    def __sub__(self, other: "GridLocation") -> "GridLocation":
        """Subtract another GridLocation from this one."""
        return GridLocation([self.pos_0 - other.pos_0, self.pos_1 - other.pos_1])

    def adjacent(self, other: "GridLocation") -> bool:
        return self.manhattan(other) == 1

    def as_tuple(self) -> tuple[int, int]:
        return (self.pos_0, self.pos_1)

    def in_bounds(self, max_0: int, max_1: int) -> bool:
        return (0 <= self.pos_0 <= max_0) and (0 <= self.pos_1 <= max_1)

    def manhattan(self, other: "GridLocation") -> int:
        return abs(self.pos_0 - other.pos_0) + abs(self.pos_1 - other.pos_1)

    def neighbours(self, *, cardinal_only: bool) -> list["GridLocation"]:
        """Return the 4 orthogonal neighbours, or all 8 if diagonal is True."""
        if cardinal_only:
            return [self.north(), self.east(), self.south(), self.west()]
        return [
            self.north(),
            self.northeast(),
            self.east(),
            self.southeast(),
            self.south(),
            self.southwest(),
            self.west(),
            self.northwest(),
        ]

    def north(self) -> "GridLocation":
        return self + NORTH

    def northeast(self) -> "GridLocation":
        return self + NORTH + EAST

    def east(self) -> "GridLocation":
        return self + EAST

    def southeast(self) -> "GridLocation":
        return self + SOUTH + EAST

    def south(self) -> "GridLocation":
        return self + SOUTH

    def southwest(self) -> "GridLocation":
        return self + SOUTH + WEST

    def west(self) -> "GridLocation":
        return self + WEST

    def northwest(self) -> "GridLocation":
        return self + NORTH + WEST


class GridVector(GridLocation):
    __slots__ = ()

    def clockwise_90(self) -> "GridVector":
        return _CLOCKWISE[self]

    def anticlockwise_90(self) -> "GridVector":
        return _ANTICLOCKWISE[self]


# Directions
NORTH = GridVector((-1, 0))
EAST = GridVector((0, 1))
SOUTH = GridVector((1, 0))
WEST = GridVector((0, -1))

_CLOCKWISE = {NORTH: EAST, EAST: SOUTH, SOUTH: WEST, WEST: NORTH}
_ANTICLOCKWISE = {v: k for k, v in _CLOCKWISE.items()}

arrow_vectors = {"^": NORTH, ">": EAST, "v": SOUTH, "<": WEST}
direction_vectors = {"U": NORTH, "R": EAST, "D": SOUTH, "L": WEST}
grid_vectors = {"north": NORTH, "east": EAST, "south": SOUTH, "west": WEST}
