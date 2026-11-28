import pytest

from interfaces import Shape
from models import Circle, Point, Rectangle, Style, TextLabel


@pytest.mark.parametrize(
    "shape",
    [
        Circle(Point(1, 2), 3),
        Rectangle(Point(0, 0), 10, 5),
        TextLabel(Point(4, 5), "текст"),
    ],
)
def test_clone_returns_equal_copy_of_same_type(shape: Shape) -> None:
    copy = shape.clone()

    assert copy is not shape
    assert copy == shape
    assert type(copy) is type(shape)


def test_clone_does_not_share_mutable_style() -> None:
    original = Circle(Point(0, 0), 1, Style(fill="lightblue"))
    copy = original.clone()
    copy.style.fill = "crimson"

    assert original.style.fill == "lightblue"
