from typing import Protocol


class Output[T](Protocol):
    def write(self, t: float, state: T) -> None: ...

    def set_state(self, state_cls: type[T]) -> None: ...
