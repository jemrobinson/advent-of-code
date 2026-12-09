from advent_of_code.data_loaders import load_file_as_array
from advent_of_code.grid_location import GridLocation, GridVector, grid_vectors
from advent_of_code.matrix import Matrix


class Guard:
    def __init__(self, position: GridLocation, direction: GridVector) -> None:
        self.position = position
        self.direction = direction

    def next_position(self) -> GridLocation:
        return self.position + self.direction

    @property
    def state(self) -> tuple[GridLocation, GridVector]:
        return (self.position, self.direction)

    def turn(self) -> None:
        self.direction = self.direction.clockwise_90()


class LabMaze:
    def __init__(self, filename: str) -> None:
        self.matrix = Matrix[str](load_file_as_array(filename))
        # Record the starting position then mark it as floor
        self.start = self.matrix.find("^")[0]
        self.matrix.set(self.start, ".")
        self.visited: set[tuple[GridLocation, GridVector]] = set()

    def step(self, guard: Guard) -> bool:
        """Take a step and return whether the guard has left the map."""
        # Raise an exception if we visit a previous state as this indicates a loop
        if guard.state in self.visited:
            msg = f"Found a loop at {guard.state}"
            raise StopIteration(msg)
        self.visited.add(guard.state)
        # If the next position is invalid we are leaving the map
        next_position = guard.next_position()
        if not self.matrix.contains(next_position):
            return True
        # Otherwise move or turn
        if self.matrix.get(next_position) == "#":
            guard.turn()
        else:
            guard.position = next_position
        return False

    def walk(self) -> int:
        self.visited = set()
        guard = Guard(self.start, grid_vectors["north"])
        while not self.step(guard):
            pass
        return len({location for location, _ in self.visited})

    def count_loops(self) -> int:
        # Only changes to non-starting positions on the guard's route can cause a loop
        self.walk()
        guard_route = {loc for loc, _ in self.visited if loc != self.start}
        # Add an obstruction, walk, then remove it again
        n_loops = 0
        for location in guard_route:
            self.matrix.set(location, "#")
            try:
                self.walk()
            except StopIteration:
                n_loops += 1
            self.matrix.set(location, ".")
        return n_loops
