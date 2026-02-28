from pathlib import Path

import msgspec

from plasmas.config import EngineConfig, EngineType, Engine
from plasmas.particle import Engine as ParticleEngine, Config as ParticleConfig
from plasmas.registry import Registry

registry = Registry()
registry.register_engine(
    EngineType.PARTICLE,
    engine_class=ParticleEngine,
    config_class=ParticleConfig,
)


class InvalidConfigError(Exception):
    """Custom exception for invalid configuration files."""


def read_config_from_json(config_path: Path) -> Engine:
    raw_config = config_path.read_bytes()

    try:
        engine_config = msgspec.json.decode(raw_config, type=EngineConfig)
    except msgspec.DecodeError as e:
        raise InvalidConfigError from e

    engine_class, config_class = registry.get_engine_class(engine_config.engine)

    config = msgspec.json.decode(engine_config.config, type=config_class)

    return engine_class.from_config(config)
