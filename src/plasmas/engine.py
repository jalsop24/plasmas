from dataclasses import dataclass, field

from .models import Particle
from .potentials import Potential
from .outputs import Output


def kinetic_energy(particle: Particle) -> float:
    return 0.5 * particle.m * particle.v**2


@dataclass
class State:
    particle: Particle
    total_energy: float


@dataclass
class Engine:
    particle: Particle
    potential: Potential
    output: Output

    _t: float = field(default=0.0, init=False)

    def run(self, n_steps: int, dt: float) -> None:
        self._write_state()
        for _ in range(n_steps):
            self._step(dt)
            self._write_state()

    def _step(self, dt: float) -> None:
        self.particle.x += self.particle.v * dt

        force = self.potential.field(self.particle)
        self.particle.v += force * dt / self.particle.m

        self._t += dt

    def total_energy(self) -> float:
        return kinetic_energy(self.particle) + self.potential.energy(self.particle)

    def _write_state(self) -> None:
        self.output.write(
            self._t,
            state=State(
                particle=self.particle,
                total_energy=self.total_energy(),
            ),
        )
