from abc import ABC, abstractmethod
from typing import Self


class Shape(ABC):
    @abstractmethod
    def move(self, dx: float, dy: float) -> None:
        """Перемещает фигуру на заданное смещение."""
        raise NotImplementedError

    @abstractmethod
    def clone(self) -> Self:
        """Возвращает независимую копию фигуры с собственной копией стиля."""
        raise NotImplementedError
