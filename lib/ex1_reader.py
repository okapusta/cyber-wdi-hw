from dataclasses import dataclass, field
import csv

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

    def as_dict(self):
        pass
