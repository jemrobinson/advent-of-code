from itertools import groupby
from typing import Literal

from advent_of_code.data_loaders import load_file_as_string


class Block:
    pass


class File(Block):
    def __init__(self, id_: int) -> None:
        self.id_ = id_

    def __eq__(self, other: object) -> bool:
        """Equality operator for comparing two file blocks."""
        if not isinstance(other, File):
            return False
        return self.id_ == other.id_

    def __hash__(self) -> int:
        """Define hash of the file block."""
        return hash(self.id_)


class Empty(Block):
    pass


class FileSystem:
    def __init__(self, filename: str) -> None:
        self.disk_map = load_file_as_string(filename)

    def expand_map(self) -> list[Block]:
        is_file = True
        file_id = 0
        output: list[Block] = []
        for char in self.disk_map:
            if is_file:
                output.extend([File(file_id) for _ in range(int(char))])
                file_id += 1
                is_file = False
            else:
                output.extend([Empty() for _ in range(int(char))])
                is_file = True
        return output

    def compact_aggressive(self) -> list[Block]:
        disk_map = self.expand_map()
        idx_file, idx_empty = len(disk_map) - 1, 0
        while True:
            # Find the index of the last file and the first empty block
            while not isinstance(disk_map[idx_file], File):
                idx_file -= 1
            while not isinstance(disk_map[idx_empty], Empty):
                idx_empty += 1
            # If the last file block is earlier than the first empty block we can terminate
            if idx_file < idx_empty:
                break
            # Swap blocks in-place to avoid creating new objects
            disk_map[idx_empty], disk_map[idx_file] = (
                disk_map[idx_file],
                disk_map[idx_empty],
            )
        return disk_map

    def compact_conservative(self) -> list[Block]:
        disk_map = self.expand_map()
        if not isinstance(disk_map[-1], File):
            raise TypeError
        file_id = disk_map[-1].id_

        # Find the starting position and size of each file in the disk map
        file_positions: dict[int, tuple[int, int]] = {}
        for idx, block in enumerate(disk_map):
            if isinstance(block, File):
                start, size = file_positions.get(block.id_, (idx, 0))
                file_positions[block.id_] = (start, size + 1)

        # Find locations of all empty blocks and group them into sequences
        empty_positions = [
            idx for idx, block in enumerate(disk_map) if isinstance(block, Empty)
        ]
        empty_sequences = [
            (len(group), group[0][1])
            for group in [
                list(g)
                for _, g in groupby(enumerate(empty_positions), lambda x: x[1] - x[0])
            ]
        ]

        while file_id >= 0:
            # Get starting position and size of this file
            file_start, file_size = file_positions[file_id]

            # Find the first empty sequence to the left of the file position that is
            # large enough to hold it
            for idx, (empty_size, empty_start) in enumerate(empty_sequences):
                if empty_start > file_start:
                    break
                if empty_size >= file_size:
                    # Swap file with empty space
                    disk_map[empty_start : empty_start + file_size] = disk_map[
                        file_start : file_start + file_size
                    ]
                    disk_map[file_start : file_start + file_size] = [
                        Empty()
                    ] * file_size
                    # Add the remaining empty space into the list of empty sequences.
                    # Ignore the space at the end since no files are to the right of it
                    empty_sequences[idx] = (
                        empty_size - file_size,
                        empty_start + file_size,
                    )
                    break

            # Check next file
            file_id -= 1
        return disk_map

    def checksum(self, strategy: Literal["aggressive", "conservative"]) -> int:
        if strategy == "aggressive":
            disk_map = self.compact_aggressive()
        elif strategy == "conservative":
            disk_map = self.compact_conservative()
        else:
            msg = f"Unknown strategy {strategy}"
            raise ValueError(msg)
        return sum(
            [
                (idx * block.id_)
                for idx, block in enumerate(disk_map)
                if isinstance(block, File)
            ]
        )
