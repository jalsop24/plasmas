from dataclasses import dataclass
from collections.abc import Sequence

import numpy as np

from plasmas.simple.config import Config
from plasmas.outputs import Output

# Physical constants
mu0 = 4 * np.pi * 1e-7
kB = 1.380649e-23  # J/K
eV = 1.602176634e-19
Efusion = 17.6e6 * eV  # J per D-T reaction


@dataclass
class State:
    time: float
    temp: float
    density: float
    b_field: float
    volume: float
    b_energy: float
    power_density: float


@dataclass
class ZeroDimensionalPlasma:
    config: Config

    @classmethod
    def from_config(cls, config: Config) -> "ZeroDimensionalPlasma":
        return cls(config=config)

    def R(self, t: float):
        return self.config.R0 * (
            1 - self.config.compression * np.sin(self.config.omega * t)
        )

    def compression_ratio(self, R: float):
        return self.config.R0 / R

    def fusion_reactivity(self, T: float):
        """
        Approximate D-T reactivity (m^3/s)
        Valid roughly 5 - 25 keV
        """
        T_keV = T / (1e3 * eV)
        return 1e-24 * T_keV**2 * np.exp(-20 / T_keV)

    def fusion_power_density(self, n: float, T: float):
        sigma_v = self.fusion_reactivity(T)
        return n**2 * sigma_v * Efusion

    def run(self, output: Output[State]):
        t_max = 1 / self.config.frequency
        t = np.linspace(0, t_max, self.config.n_steps)

        output.set_state(State)

        for ti in t:
            R = self.R(ti)
            C = self.compression_ratio(R)

            n = self.config.n0 * C**3
            T = self.config.T0 * C**2
            B = self.config.B0 * C**2
            V = 4 / 3 * np.pi * R**3

            state = State(
                time=ti,
                density=n,
                temp=T,
                b_field=B,
                volume=V,
                b_energy=calc_magnetic_energy(B, V),
                power_density=self.fusion_power_density(n, T) * V,
            )
            output.write(t=ti, state=state)


def calc_magnetic_energy(B: float, V: float):
    return B**2 / (2 * mu0) * V


def stats(config: Config, simulation: Sequence[State]):
    peak_T = max(s.temp for s in simulation)
    peak_B = max(s.b_field for s in simulation)

    min_B_enery = min(s.b_energy for s in simulation)
    max_B_energy = max(s.b_energy for s in simulation)
    delta_U_B = max_B_energy - min_B_enery

    t = np.array(s.time for s in simulation)
    fusion_power = np.array(s.power_density for s in simulation)
    E_fusion = np.trapezoid(fusion_power, t)

    return {
        "peak_temperature_keV": peak_T / (1e3 * eV),
        "peak_field_T": peak_B,
        "fusion_energy_per_pulse_J": E_fusion,
        "magnetic_energy_swing_J": delta_U_B,
        "fusion_power_avg_W": E_fusion * config.frequency,
    }
