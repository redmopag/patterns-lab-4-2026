from __future__ import annotations

from interfaces import Shape
from memento import DocumentMemento


class DrawingDocument:
    def __init__(self) -> None:
        self._shapes: list[Shape] = []

    def add(self, shape: Shape) -> None:
        self._shapes.append(shape)

    def remove(self, shape: Shape) -> None:
        self._shapes.remove(shape)

    def shapes(self) -> tuple[Shape, ...]:
        return tuple(self._shapes)

    def move_all(self, dx: float, dy: float) -> None:
        for shape in self._shapes:
            shape.move(dx, dy)

    def save(self) -> DocumentMemento:
        # здесь Prototype работает на Memento: снимок строится из клонов,
        # поэтому дальнейшие правки документа не затрагивают снимок
        return DocumentMemento(shape.clone() for shape in self._shapes)

    def restore(self, memento: DocumentMemento) -> None:
        # повторное клонирование: документ не получает те же объекты, что
        # хранятся внутри снимка; один снимок можно применять многократно
        self._shapes = [shape.clone() for shape in memento._shapes]
