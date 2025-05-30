from dataclasses import dataclass, field
from typing import Protocol

from .models import Particle


class Output(Protocol):
    def write(self, t: float, particle: Particle) -> None: ...


class Potential(Protocol):
    def field(self, particle: Particle) -> float: ...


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

    def _write_state(self) -> None:
        self.output.write(self._t, self.particle)
