from pathlib import Path

import msgspec

from plasmas.config import Engine, EngineConfig
from plasmas.engines import registry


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
