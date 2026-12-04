from advent_of_code.data_loaders import load_file_as_lines


class BarcodePrinter:
    def __init__(self, filename: str) -> None:
        self.barcodes = [line.strip() for line in load_file_as_lines(filename)]
        self.colours = ["r", "o", "y", "g", "b", "v"]

    def number_of_instructions(self, *, ignore_newlines: bool = False) -> int:
        if ignore_newlines:
            return self.shortest_subsequence("".join(self.barcodes))
        return sum(self.shortest_subsequence(barcode) for barcode in self.barcodes)

    def shortest_subsequence(self, barcode: str) -> int:
        for sequence_length in range(1, len(barcode) + 1):
            option_sets = [
                set(barcode[position::sequence_length])
                for position in range(sequence_length)
            ]
            n_options = [len(option_set - {"?"}) for option_set in option_sets]
            if all(n_option <= 1 for n_option in n_options):
                return sequence_length
        return len(barcode)
