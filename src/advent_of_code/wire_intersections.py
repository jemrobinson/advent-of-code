from advent_of_code.data_loaders import load_file_as_lines


class WireIntersections:
    def __init__(self, filename: str) -> None:
        wires = load_file_as_lines(filename)
        self.wire_1 = wires[0].split(",")
        self.wire_2 = wires[1].split(",")

    @staticmethod
    def manhattan(point: tuple[int, int]) -> int:
        return abs(point[0]) + abs(point[1])

    @staticmethod
    def traverse_path(
        start: tuple[int, int], commands: list[str]
    ) -> list[tuple[int, int]]:
        path = [start]
        for command in commands:
            direction = command[0]
            distance = int(command[1:])
            for _ in range(distance):
                x, y = path[-1]
                if direction == "R":
                    path.append((x + 1, y))
                elif direction == "L":
                    path.append((x - 1, y))
                elif direction == "U":
                    path.append((x, y + 1))
                elif direction == "D":
                    path.append((x, y - 1))
                else:
                    msg = f"Did not recognise direction '{direction}'"
                    raise ValueError(msg)
        return path

    def get_intersections(self) -> list[tuple[int, int]]:
        path_1 = self.traverse_path((0, 0), self.wire_1)
        path_2 = self.traverse_path((0, 0), self.wire_2)
        return list(set(path_1[1:]) & set(path_2[1:]))

    def path_to_closest_intersection(self) -> int:
        intersections = self.get_intersections()
        distances = [self.manhattan(point) for point in intersections]
        return min(distances)

    def path_to_shortest_intersection(self) -> int:
        intersections = self.get_intersections()
        path_1 = self.traverse_path((0, 0), self.wire_1)
        path_2 = self.traverse_path((0, 0), self.wire_2)
        return min([path_1.index(p) + path_2.index(p) for p in intersections])
