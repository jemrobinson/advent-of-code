from collections import deque
from typing import Literal

import numpy as np
import scipy

from advent_of_code.data_loaders import load_file_as_lines


class LocationInstructions:
    def __init__(self, filename: str) -> None:
        self.locations: dict[str, tuple[int, int]] = {}
        self.queue: deque[list[str]] = deque(
            line.strip().replace(",", " ").split()
            for line in load_file_as_lines(filename)
        )

    def coordinates(
        self, target: str, *, method: Literal["naive", "linalg"]
    ) -> tuple[int, int]:
        if method == "naive":
            while target not in self.locations:
                self.resolve()
        elif method == "linalg":
            self.least_squares()
        return self.locations[target]

    def least_squares(self) -> None:
        # Decompose each instruction into sum(k_i * N_i) = complex(x, y)
        equations: list[tuple[dict[str, int], complex]] = []
        for words in self.queue:
            match words:
                # N = (x, y) => {N: 1} to (x, y)
                case [name, "is", "at", x, y]:
                    equations.append(({name: 1}, complex(int(x), int(y))))
                # N - R = (dx, dy) => {N: 1, R: -1} to (dx, dy)
                case [name, "is", dx, dy, "from", reference]:
                    equations.append(
                        ({name: 1, reference: -1}, complex(int(dx), int(dy)))
                    )
                # 2N - A - B = 0 => {N: 2, A: -1, B: -1} to (0, 0)
                case [name, "is", "between", between_1, "and", between_2]:
                    equations.append(
                        ({name: 2, between_1: -1, between_2: -1}, complex(0, 0))
                    )
        # Identify and order all variable names used
        variable_names = sorted(set().union(*(equation[0] for equation in equations)))
        # Build the 2D n_equations x n_variables matrix
        coefficients = np.zeros((len(equations), len(variable_names)))
        for idx_row, (variables, _) in enumerate(equations):
            for variable_name, coefficient in variables.items():
                coefficients[idx_row, variable_names.index(variable_name)] = coefficient
        # Build the 1D values array
        values = np.array([value for _, value in equations], dtype=complex)
        # Solve with least-squares to allow for float approximations
        solution, _, _, _ = scipy.linalg.lstsq(coefficients, values)
        # Record solved positions for each variable
        for idx, variable_name in enumerate(variable_names):
            self.locations[variable_name] = (
                round(solution[idx].real),
                round(solution[idx].imag),
            )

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
