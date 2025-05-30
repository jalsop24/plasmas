from typing import Protocol
from plasmas.models import Particle


class Potential(Protocol):
    def field(self, particle: Particle) -> float: ...

    def energy(self, particle: Particle) -> float: ...
