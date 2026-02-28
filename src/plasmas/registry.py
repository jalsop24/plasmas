from dataclasses import dataclass, field

from plasmas.config import EngineType, Engine


@dataclass
class Registry:
    _mapping: dict[EngineType, tuple[type[Engine], type]] = field(
        default_factory=dict, init=False
    )

    def register_engine[T](
        self,
        engine_type: EngineType,
        engine_class: type[Engine[T]],
        config_class: type[T],
    ) -> None:
        if engine_type in self._mapping:
            raise ValueError(
                f"Already registered engine {engine_type} -> {engine_class}"
            )

        self._mapping[engine_type] = (engine_class, config_class)

    def get_engine_class[T](
        self, engine_type: EngineType
    ) -> tuple[type[Engine[T]], type[T]]:
        return self._mapping[engine_type]
