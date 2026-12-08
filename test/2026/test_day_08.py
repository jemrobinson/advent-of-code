from advent_of_code.neutrino_collector import NeutrinoCollector


def test_part_one() -> None:
    collector = NeutrinoCollector("2026/day-8.test.txt")
    assert collector.password() == "dceacbed"
