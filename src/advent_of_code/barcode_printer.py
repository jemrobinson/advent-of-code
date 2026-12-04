import itertools
from collections.abc import Generator

from advent_of_code.data_loaders import load_file_as_lines


class BarcodePrinter:
    def __init__(self, filename: str) -> None:
        self.barcodes = [line.strip() for line in load_file_as_lines(filename)]
        self.colours = ["r", "o", "y", "g", "b", "v"]

    def match(self, subsequence: str, barcode: str) -> bool:
        return all(
            a == b or a == "?" or b == "?"  # noqa: PLR1714
            for a, b in zip((subsequence * len(barcode)), barcode, strict=False)
        )

    def number_of_instructions(self) -> int:
        return sum(len(self.shortest_subsequence(barcode)) for barcode in self.barcodes)

    def subsequences(self, barcode: str) -> Generator[str, None, None]:
        for length in range(1, len(barcode) + 1):
            raw_subsequence = barcode[:length]
            options = [self.colours if c == "?" else [c] for c in raw_subsequence]
            yield from ("".join(chars) for chars in itertools.product(*options))

    def shortest_subsequence(self, barcode: str) -> str:
        for subsequence in self.subsequences(barcode):
            if self.match(subsequence, barcode):
                return subsequence
        return barcode
