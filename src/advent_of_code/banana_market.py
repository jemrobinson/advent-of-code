from collections import defaultdict
from itertools import pairwise

from advent_of_code.data_loaders import load_file_as_lines

PriceSequence = tuple[int, int, int, int]


class Buyer:
    def __init__(self, initial_secret: int, n_secrets: int) -> None:
        self.secrets = Buyer.generate_secrets(initial_secret, n_secrets)
        self.prices = [secret % 10 for secret in self.secrets]
        diffs = [p[1] - p[0] for p in pairwise(self.prices)]
        # Pad with None so that index i lines up with self.prices[i]
        self.price_diffs: list[int | None] = [None, *diffs]
        self.diff_sequences: list[PriceSequence | None] = [None] * 4 + [
            (diffs[idx], diffs[idx + 1], diffs[idx + 2], diffs[idx + 3])
            for idx in range(len(diffs) - 3)
        ]

    @staticmethod
    def generate_secrets(initial_secret: int, n_to_generate: int) -> list[int]:
        secrets = [initial_secret]
        while len(secrets) < n_to_generate + 1:
            next_secret = secrets[-1]
            next_secret ^= next_secret << 6  # multiply by 64 and XOR
            next_secret %= 16777216  # take modulus
            next_secret ^= next_secret >> 5  # divide by 32 and XOR
            next_secret %= 16777216  # take modulus
            next_secret ^= next_secret << 11  # multiply by 2048 and XOR
            next_secret %= 16777216  # take modulus
            secrets.append(next_secret)
        return secrets

    def price_at_sequence(self, sequence: PriceSequence) -> int:
        try:
            return self.prices[self.diff_sequences.index(sequence)]
        except (IndexError, ValueError):
            return 0


class BananaMarket:
    def __init__(self, filename: str, n_secrets: int = 2000) -> None:
        self.buyers = [
            Buyer(int(line), n_secrets) for line in load_file_as_lines(filename)
        ]

    def best_sequence(self) -> PriceSequence:
        sequences: dict[PriceSequence, int] = defaultdict(int)
        for buyer in self.buyers:
            seen = set()
            for price, sequence in zip(buyer.prices, buyer.diff_sequences, strict=True):
                if sequence is not None and sequence not in seen:
                    seen.add(sequence)
                    sequences[sequence] += price
        return max(sequences, key=sequences.__getitem__)

    def most_bananas(self) -> int:
        return self.price_at_sequence(self.best_sequence())

    def price_at_sequence(self, sequence: PriceSequence) -> int:
        return sum(buyer.price_at_sequence(sequence) for buyer in self.buyers)

    def sum_buyer_secrets(self) -> int:
        return sum(buyer.secrets[-1] for buyer in self.buyers)
