from dataclasses import dataclass
import json

from plasmas.models import Particle
from plasmas.potentials import Potential, SpringPotential


class InvalidConfigError(Exception):
    """Custom exception for invalid configuration files."""


@dataclass
class Config:
    """Configuration for the simulation."""

    dt: float
    n_steps: int

    particle: Particle
    potential: Potential


def read_config_from_json(config_path: str) -> Config:
    with open(config_path, "rb") as f:
        config_data = json.load(f)

    if not isinstance(config_data, dict):
        raise InvalidConfigError("Configuration file must be a JSON object.")

    return read_config_from_dict(config_data)


def read_config_from_dict(config_data: dict) -> Config:
    if "particle" not in config_data or "potential" not in config_data:
        raise InvalidConfigError(
            "Configuration file must contain 'particle' and 'potential' sections."
        )

    dt, n_steps = parse_engine_params(config_data)
    particle = parse_particle(config_data["particle"])
    potential = parse_potential(config_data["potential"])

    return Config(
        dt=dt,
        n_steps=n_steps,
        particle=particle,
        potential=potential,
    )


def parse_engine_params(config_data: dict) -> tuple[float, int]:
    match config_data:
        case {"dt": float() as dt, "n_steps": int() as n_steps}:
            return dt, n_steps
        case _:
            raise InvalidConfigError(
                "Configuration file must contain 'dt' and 'n_steps'."
            )


def parse_particle(particle_data: dict) -> Particle:
    match particle_data:
        case {"x": float() as x, "v": float() as v, "m": float() as m}:
            return Particle(x=x, v=v, m=m)
        case _:
            raise InvalidConfigError("Particle data must contain 'x' and 'v'.")


def parse_potential(potential_data: dict) -> Potential:
    match potential_data:
        case {"type": "spring", **params}:
            try:
                return SpringPotential(**params)
            except TypeError as e:
                raise InvalidConfigError(
                    f"Invalid parameters for SpringPotential: {e}"
                ) from e
        case _:
            raise InvalidConfigError("Potential data must contain 'type'.")
