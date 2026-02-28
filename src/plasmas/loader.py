from pathlib import Path
from dataclasses import dataclass

import msgspec

from plasmas.config import Engine, EngineConfig, EngineType
from plasmas.engines import registry


@dataclass
class LoadedSimulation:
    engine_type: EngineType
    engine: Engine


class InvalidConfigError(Exception):
    """Custom exception for invalid configuration files."""


def read_config_from_json(config_path: Path) -> LoadedSimulation:
    raw_config = config_path.read_bytes()

    try:
        engine_config = msgspec.json.decode(raw_config, type=EngineConfig)
    except msgspec.DecodeError as e:
        raise InvalidConfigError from e

    engine_class, config_class = registry.get_engine_class(engine_config.engine)

    config = msgspec.json.decode(engine_config.config, type=config_class)

    return LoadedSimulation(
        engine_type=engine_config.engine,
        engine=engine_class.from_config(config),
    )
