from dataclasses import dataclass, field

from .models import Particle
from ..potentials import Potential, SpringPotential
from ..outputs import Output


@dataclass
class Config:
    """Configuration for the simulation."""

    dt: float
    n_steps: int

    particle: Particle
    potential: SpringPotential


def kinetic_energy(particle: Particle) -> float:
    return 0.5 * particle.m * particle.v**2


@dataclass
class State:
    particle_x: float
    particle_v: float
    total_energy: float


@dataclass
class Engine:
    particle: Particle
    potential: Potential
    n_steps: int
    dt: float

    _t: float = field(default=0.0, init=False)

    @classmethod
    def from_config(cls, config: Config) -> "Engine":
        return cls(
            particle=config.particle,
            potential=config.potential,
            n_steps=config.n_steps,
            dt=config.dt,
        )

    def run(self, output: Output) -> None:
        output.set_state(State)
        self._write_state(output)
        for _ in range(self.n_steps):
            self._step(self.dt)
            self._write_state(output)

    def _step(self, dt: float) -> None:
        self.particle.x += self.particle.v * dt

        force = self.potential.field(self.particle)
        self.particle.v += force * dt / self.particle.m

        self._t += dt

    def total_energy(self) -> float:
        return kinetic_energy(self.particle) + self.potential.energy(self.particle)

    def _write_state(self, output: Output) -> None:
        output.write(
            self._t,
            state=State(
                particle_x=self.particle.x,
                particle_v=self.particle.v,
                total_energy=self.total_energy(),
            ),
        )
