from dataclasses import dataclass, field, replace

from interfaces import Shape

from .geometry import Point
from .style import Style


@dataclass
class Circle(Shape):
    center: Point
    radius: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.center = Point(self.center.x + dx, self.center.y + dy)

    def clone(self) -> Circle:
        # Point заморожен, разделяем безопасно; Style изменяем, поэтому копируем
        return Circle(self.center, self.radius, replace(self.style))


@dataclass
class Rectangle(Shape):
    top_left: Point
    width: float
    height: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.top_left = Point(self.top_left.x + dx, self.top_left.y + dy)

    def clone(self) -> Rectangle:
        return Rectangle(self.top_left, self.width, self.height, replace(self.style))


@dataclass
class TextLabel(Shape):
    position: Point
    text: str
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.position = Point(self.position.x + dx, self.position.y + dy)

    def clone(self) -> TextLabel:
        return TextLabel(self.position, self.text, replace(self.style))
