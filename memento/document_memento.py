from collections.abc import Iterable

from interfaces import Shape


class DocumentMemento:
    """Снимок состояния документа. Копии фигур создаёт originator
    (DrawingDocument.save); для History снимок непрозрачен: содержимое
    читает только restore (широкий интерфейс снимка из GoF)."""

    def __init__(self, shapes: Iterable[Shape]) -> None:
        self._shapes: tuple[Shape, ...] = tuple(shapes)
