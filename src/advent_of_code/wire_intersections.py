from advent_of_code.data_loaders import load_file_as_lines

DIRECTIONS = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}


class WireIntersections:
    def __init__(self, filename: str) -> None:
        wire_1, wire_2 = (line.split(",") for line in load_file_as_lines(filename)[:2])
        self.path_1 = self.traverse_path((0, 0), wire_1)
        self.path_2 = self.traverse_path((0, 0), wire_2)

    @property
    def intersections(self) -> list[tuple[int, int]]:
        return list(set(self.path_1.keys()) & set(self.path_2.keys()))

    @staticmethod
    def traverse_path(
        start: tuple[int, int], commands: list[str]
    ) -> dict[tuple[int, int], int]:
        visited: dict[tuple[int, int], int] = {}
        x, y, steps = start[0], start[1], 0
        for command in commands:
            dx, dy = DIRECTIONS[command[0]]
            for _ in range(int(command[1:])):
                x, y, steps = x + dx, y + dy, steps + 1
                if (x, y) not in visited:
                    visited[(x, y)] = steps
        return visited

    def path_to_closest_intersection(self) -> int:
        return min((abs(x) + abs(y)) for x, y in self.intersections)

    def path_to_shortest_intersection(self) -> int:
        return min(
            (self.path_1[point] + self.path_2[point]) for point in self.intersections
        )
