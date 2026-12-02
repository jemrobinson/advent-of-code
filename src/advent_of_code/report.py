from typing import TYPE_CHECKING, Any, Self, override

import pandas as pd

from advent_of_code.data_loaders import load_file_as_lines

if TYPE_CHECKING:
    _IntSeries = pd.Series[int]
else:
    _IntSeries = pd.Series


class Report(_IntSeries):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.threshold: int = 3

    def __new__(cls, *args: Any, **kwargs: Any) -> Self:  # noqa: ARG004
        return object.__new__(cls)

    def is_safe(self) -> bool:
        diffs = self.diff()[1:]
        all_inc = diffs[diffs > 0].shape == diffs.shape
        all_dec = diffs[diffs < 0].shape == diffs.shape
        if not (all_inc or all_dec):
            return False
        if any(diffs.abs() > self.threshold):  # noqa: SIM103
            return False
        return True


class ReportWithDampener(Report):
    @override
    def is_safe(self) -> bool:
        for idx in range(self.size):
            subseries = self.drop(idx)
            if Report(subseries).is_safe():
                return True
        return False


def load_reports(filename: str) -> list[Report]:
    return [
        Report([int(x.strip()) for x in line.split(" ")])
        for line in load_file_as_lines(filename)
    ]


def load_reports_with_dampener(filename: str) -> list[ReportWithDampener]:
    return [
        ReportWithDampener([int(x.strip()) for x in line.split(" ")])
        for line in load_file_as_lines(filename)
    ]
