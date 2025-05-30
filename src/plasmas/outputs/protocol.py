from typing import Protocol

from plasmas.models import Particle


class Output(Protocol):
    def write(self, t: float, particle: Particle, total_energy: float) -> None: ...
