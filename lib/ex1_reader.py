from dataclasses import dataclass
import csv

@dataclass
class Ex1Reader:
    """
        Reads data for ex1
    """
    location: str
    delimiter: str

    def as_dict(self):
        pass
