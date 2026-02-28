from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Config:
    n_steps: int

    R0: float = 0.2
    "Initial radius of plasma (m)"

    n0: float = 5e20
    "Particle density"

    T0: float = 1.0
    "Initial temperature"

    compression: float = 0.6
    "Fractional compression (Rmin = R0*(1-compression))"

    frequency: float = 3000.0
    "Frequency of compression"

    B0: float = 1.0
    "Initial magnetic flux density"

    @property
    def omega(self) -> float:
        return 2 * np.pi * self.frequency
