from plasmas.models import Particle
from dataclasses import dataclass


@dataclass
class SpringPotential:
    k: float
    x0: float

    def field(self, particle: Particle) -> float:
        return self.k * (self.x0 - particle.x)

    def energy(self, particle: Particle) -> float:
        return 0.5 * self.k * (self.x0 - particle.x) ** 2
