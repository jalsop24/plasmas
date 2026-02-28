from dataclasses import dataclass


@dataclass
class Particle:
    x: float
    v: float
    m: float = 1.0


@dataclass
class Record:
    t: float
    particle: Particle
    total_energy: float
