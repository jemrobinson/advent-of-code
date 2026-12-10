import pathlib

import numpy as np
import numpy.typing as npt
import pandas as pd


def load_csv_as_df(filename: str, delimiter: str = ";") -> pd.DataFrame:
    input_path = pathlib.Path("data") / filename
    return pd.read_csv(input_path, delimiter=delimiter, header=None)


def load_file_as_array(filename: str) -> npt.NDArray[np.str_]:
    return load_lines_as_array(load_file_as_lines(filename))


def load_file_as_blocks(filename: str) -> list[str]:
    input_path = pathlib.Path("data") / filename
    with input_path.open() as f_input:
        data = f_input.read()
    return data.split("\n\n")


def load_file_as_lines(filename: str) -> list[str]:
    input_path = pathlib.Path("data") / filename
    with input_path.open() as f_input:
        return f_input.read().splitlines()


def load_file_as_string(filename: str) -> str:
    input_path = pathlib.Path("data") / filename
    with input_path.open() as f_input:
        return f_input.read().replace("\n", "")


def load_lines_as_array(lines: list[str]) -> npt.NDArray[np.str_]:
    return np.array([list(line) for line in lines])
