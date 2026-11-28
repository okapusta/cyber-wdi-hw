import csv
from dataclasses import dataclass, field

import numpy as np


@dataclass
class Ex1Reader:
    """
        Reads data for ex1
    """
    location: str
    delimiter: str = " "
    rows: list[list[str]] = field(init=False, repr=False)

    def __post_init__(self):
        with open(self.location, newline="") as f:
            self.rows = list(csv.reader(f, delimiter=self.delimiter))

    def as_dict(self) -> dict[str, np.ndarray]:
        """
            Splits the file into a coefficient matrix A (n×n) and constants b (n).
            First line is n; each following row is n coefficients and the constant.
        """
        n = int(self.rows[0][0])
        equations = np.array(
            [[int(value) for value in row if value] for row in self.rows[1 : n + 1]]
        )
        return {"A": equations[:, :n], "b": equations[:, n]}
