from itertools import permutations

from advent_of_code.data_loaders import load_file_as_array
from advent_of_code.grid_location import GridLocation
from advent_of_code.matrix import StrMatrix


class ForestGrid:
    def __init__(self, filename: str) -> None:
        self.array = StrMatrix(load_file_as_array(filename))
        self.trees = set(self.array.find("#"))

    def count_squares(self, *, aligned: bool = True) -> int:
        count = 0
        for tree_a, tree_b in permutations(self.trees, 2):
            v_a_to_b = tree_b - tree_a
            if aligned and v_a_to_b.pos_0 != 0 and v_a_to_b.pos_1 != 0:
                continue
            v_perp = GridLocation((-v_a_to_b.pos_1, v_a_to_b.pos_0))
            tree_c = tree_a + v_perp
            tree_d = tree_b + v_perp
            if tree_c in self.trees and tree_d in self.trees:
                count += 1
        return count // 4  # each square is counted 4 times, once for each corner
