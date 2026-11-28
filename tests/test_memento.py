import pytest

from document import DrawingDocument
from memento import History
from models import Circle, Point, Style, TextLabel


def test_restore_reverts_movement() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(1, 2), 3))

    snapshot = document.save()
    document.move_all(10, -5)
    document.restore(snapshot)

    assert document.shapes()[0].center == Point(1, 2)


def test_restore_reverts_in_place_style_change() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(0, 0), 1, Style(fill="lightblue")))

    snapshot = document.save()
    document.shapes()[0].style.fill = "crimson"
    document.restore(snapshot)

    assert document.shapes()[0].style.fill == "lightblue"


def test_memento_can_be_restored_twice() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(0, 0), 1))

    snapshot = document.save()
    document.move_all(5, 5)
    document.restore(snapshot)
    document.move_all(7, 7)
    document.restore(snapshot)

    assert document.shapes()[0].center == Point(0, 0)


def test_undo_and_redo_walk_through_checkpoints() -> None:
    history = History()
    document = DrawingDocument()
    document.add(Circle(Point(0, 0), 1))

    history.checkpoint(document)
    document.move_all(5, 5)
    history.checkpoint(document)
    document.add(TextLabel(Point(2, 2), "пометка"))

    history.undo(document)
    assert len(document.shapes()) == 1

    history.undo(document)
    assert document.shapes()[0].center == Point(0, 0)

    history.redo(document)
    assert document.shapes()[0].center == Point(5, 5)
    assert len(document.shapes()) == 1


def test_undo_and_redo_without_history_raise() -> None:
    history = History()
    document = DrawingDocument()

    with pytest.raises(IndexError):
        history.undo(document)

    with pytest.raises(IndexError):
        history.redo(document)


def test_new_checkpoint_discards_redo_branch() -> None:
    history = History()
    document = DrawingDocument()
    document.add(Circle(Point(0, 0), 1))

    history.checkpoint(document)
    document.move_all(1, 1)
    history.undo(document)
    history.checkpoint(document)

    with pytest.raises(IndexError):
        history.redo(document)
