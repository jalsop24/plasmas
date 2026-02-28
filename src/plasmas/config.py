from enum import Enum
from typing import Protocol

from msgspec import Struct, Raw

from plasmas.outputs import Output


class EngineType(Enum):
    PARTICLE = "particle"
    SIMPLE_PLASMA = "simple_plasma"


class EngineConfig(Struct):
    engine: EngineType

    config: Raw


class Engine[T](Protocol):
    @classmethod
    def from_config(cls, config: T) -> "Engine": ...

    def run(self, output: Output) -> None: ...
