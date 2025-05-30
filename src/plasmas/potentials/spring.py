from plasmas.models import Particle


class SpringPotential:
    def __init__(self, k: float = 1.0, x0: float = 0.0):
        self.k = k
        self.x0 = x0

    def field(self, particle: Particle) -> float:
        return self.k * (self.x0 - particle.x)

    def energy(self, particle: Particle) -> float:
        return 0.5 * self.k * (self.x0 - particle.x) ** 2
