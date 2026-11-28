from pathlib import Path

import numpy as np
import pytest
from ex1_reader import Ex1Reader

DATA_FILE = Path(__file__).parent.parent / "data" / "multipliers.txt"


@pytest.fixture
def system():
    return Ex1Reader(str(DATA_FILE)).as_dict()


def test_returns_coefficient_matrix_and_constants(system):
    assert set(system) == {"A", "b"}


def test_coefficient_matrix(system):
    np.testing.assert_array_equal(
        np.asarray(system["A"]),
        [[1, 2, 3], [-1, 2, 4], [2, 1, 1]],
    )


def test_constants(system):
    np.testing.assert_array_equal(np.asarray(system["b"]), [7, 6, 13])


def test_values_are_numbers_not_strings(system):
    assert np.asarray(system["A"]).dtype.kind in "if"
    assert np.asarray(system["b"]).dtype.kind in "if"


def test_size_matches_header(system):
    n = 3  # first line of the data file
    assert np.asarray(system["A"]).shape == (n, n)
    assert np.asarray(system["b"]).shape == (n,)


def test_reads_any_file_passed_in(tmp_path):
    path = tmp_path / "two.txt"
    path.write_text("2\n1 1 3\n1 -1 1\n")

    system = Ex1Reader(str(path)).as_dict()

    np.testing.assert_array_equal(np.asarray(system["A"]), [[1, 1], [1, -1]])
    np.testing.assert_array_equal(np.asarray(system["b"]), [3, 1])
