from typing import Protocol
from plasmas.particle.models import Particle


class Potential(Protocol):
    def field(self, particle: Particle) -> float: ...

    def energy(self, particle: Particle) -> float: ...
