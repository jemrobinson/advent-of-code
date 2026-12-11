from advent_of_code.data_loaders import load_file_as_string


class IntcodeComputer:
    def __init__(self, filename: str) -> None:
        self.opcodes = [int(i) for i in load_file_as_string(filename).split(",")]

    @staticmethod
    def step(opcodes: list[int], initial_pos: int) -> tuple[list[int], int]:
        if initial_pos >= len(opcodes):
            msg = f"Initial position {initial_pos} invalid for {len(opcodes)} opcodes."
            raise IndexError(msg)
        if opcodes[initial_pos] == 1:
            opcodes[opcodes[initial_pos + 3]] = (
                opcodes[opcodes[initial_pos + 1]] + opcodes[opcodes[initial_pos + 2]]
            )
        elif opcodes[initial_pos] == 2:  # noqa: PLR2004
            opcodes[opcodes[initial_pos + 3]] = (
                opcodes[opcodes[initial_pos + 1]] * opcodes[opcodes[initial_pos + 2]]
            )
        elif opcodes[initial_pos] == 99:  # noqa: PLR2004
            msg = "End of sequence reached"
            raise OSError(msg)
        else:
            msg = f"Unknown opcode '{opcodes[initial_pos]}'"
            raise ValueError(msg)
        return opcodes, initial_pos + 4

    @classmethod
    def process_intcodes(cls, opcodes: list[int]) -> list[int]:
        current_pos = 0
        try:
            while True:
                opcodes, current_pos = cls.step(opcodes, current_pos)
        except OSError:
            pass
        return opcodes

    def output_values(
        self, noun: int | None = None, verb: int | None = None
    ) -> list[int]:
        opcodes = self.opcodes[:]
        if noun is not None:
            opcodes[1] = noun
        if verb is not None:
            opcodes[2] = verb
        return self.process_intcodes(opcodes)

    def target_output(self, target: int) -> int:
        for noun in range(100):
            for verb in range(100):
                if self.output_values(noun, verb)[0] == target:
                    return 100 * noun + verb
        msg = f"Could not find noun and verb for target output {target}"
        raise ValueError(msg)
