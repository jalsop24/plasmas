import csv
from io import TextIOWrapper

from dataclasses import is_dataclass, astuple

from .protocol import Output


class CsvOutput[T](Output):
    def __init__(self, text_io: TextIOWrapper):
        self._writer = csv.writer(text_io)

    def write(self, t: float, state: T) -> None:
        if not is_dataclass(state):
            raise ValueError("State must be a dataclass")

        self._writer.writerow([t, *astuple(state)])  # type: ignore
