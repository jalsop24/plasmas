import csv
from io import TextIOWrapper

from plasmas.models import Particle

from .protocol import Output


class CsvOutput(Output):
    def __init__(self, text_io: TextIOWrapper):
        self._writer = csv.writer(text_io)

    def write(self, t: float, particle: Particle, total_energy: float) -> None:
        self._writer.writerow([t, particle.x, particle.v, total_energy])
