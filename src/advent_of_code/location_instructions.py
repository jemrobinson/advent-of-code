from collections import deque

from advent_of_code.data_loaders import load_file_as_lines


class LocationInstructions:
    def __init__(self, filename: str) -> None:
        self.locations: dict[str, tuple[int, int]] = {}
        self.queue: deque[list[str]] = deque(
            line.strip().replace(",", " ").split()
            for line in load_file_as_lines(filename)
        )

    def coordinates(self, target: str) -> tuple[int, int]:
        while target not in self.locations:
            self.resolve()
        return self.locations[target]

    def resolve(self) -> None:
        for _ in range(len(self.queue)):
            words = self.queue.popleft()
            if words[1:3] == ["is", "at"]:
                self.locations[words[0]] = (int(words[3]), int(words[4]))
                continue
            if words[1] == "is" and words[4] == "from":
                loc_from = self.locations.get(words[5], None)
                if loc_from:
                    self.locations[words[0]] = (
                        loc_from[0] + int(words[2]),
                        loc_from[1] + int(words[3]),
                    )
                    continue
            if words[1:3] == ["is", "between"]:
                between_1 = self.locations.get(words[3], None)
                between_2 = self.locations.get(words[5], None)
                if between_1 and between_2:
                    self.locations[words[0]] = (
                        (between_1[0] + between_2[0]) // 2,
                        (between_1[1] + between_2[1]) // 2,
                    )
                    continue
            self.queue.append(words)
