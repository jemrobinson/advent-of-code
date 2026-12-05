from collections import deque
from functools import reduce
from itertools import product

from advent_of_code.data_loaders import load_file_as_string


class FancyMicrowave:
    def __init__(self, filename: str) -> None:
        self.buttons = load_file_as_string(filename).split(" ")
        self.max_value = 10000

    def press(self, value: int, button: str) -> int:
        if button == "[bksp]":
            return value // 10
        if button == "[oct]":
            return int(f"{value:o}")
        if button[2:4] == "->":
            return int(str(value).replace(button[1], button[4]))
        if button[1] == "/":
            return value // int(button[2:-1])
        if button[1] == "*":
            return value * int(button[2:-1])
        return value * 10 + int(button[1:-1])

    def reachable_sum(self, n_button_presses: int | None) -> int:
        values = set()
        if n_button_presses is None:
            queue = deque([0])
            while queue:
                start = queue.popleft()
                for button in self.buttons:
                    value = self.press(start, button)
                    if value not in values and value < self.max_value:
                        values.add(value)
                        queue.append(value)
        else:
            for n_presses in range(n_button_presses + 1):
                for combination in product(self.buttons, repeat=n_presses):
                    values.add(reduce(self.press, combination, 0))
        return sum(values)
