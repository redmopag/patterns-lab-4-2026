from __future__ import annotations

from typing import TYPE_CHECKING

from .document_memento import DocumentMemento

if TYPE_CHECKING:
    # импорт только для аннотаций: document импортирует пакет memento на
    # этапе исполнения, прямой импорт создал бы циклическую зависимость
    from document import DrawingDocument


class History:
    """Caretaker: хранит снимки в двух стеках и управляет undo/redo.
    Устройство снимков не читает: для History это непрозрачные токены."""

    def __init__(self) -> None:
        self._undo_stack: list[DocumentMemento] = []
        self._redo_stack: list[DocumentMemento] = []

    def checkpoint(self, document: DrawingDocument) -> None:
        """Запоминает состояние документа до очередной правки."""
        self._undo_stack.append(document.save())
        # новая правка отбрасывает отменённую ветку redo (как в редакторах)
        self._redo_stack.clear()

    def undo(self, document: DrawingDocument) -> None:
        if not self._undo_stack:
            raise IndexError("Нет операций для отмены")
        memento = self._undo_stack.pop()
        self._redo_stack.append(document.save())
        document.restore(memento)

    def redo(self, document: DrawingDocument) -> None:
        if not self._redo_stack:
            raise IndexError("Нет операций для повтора")
        memento = self._redo_stack.pop()
        self._undo_stack.append(document.save())
        document.restore(memento)
