import pytest

from advent_of_code.recursive_warehouse import RecursiveWarehouse


@pytest.mark.parametrize(("expansions", "expected"), [(0, 40), (8, 19472200)])
def test_part_one(expansions: int, expected: int) -> None:
    warehouse = RecursiveWarehouse("2026/day-12.test.txt")
    assert warehouse.fewest_steps(n_expansions=expansions) == expected
