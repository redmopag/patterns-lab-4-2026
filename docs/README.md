# Структурная диаграмма

```mermaid
classDiagram
    direction LR

    class Shape {
        <<interface>>
        +move(dx: float, dy: float)
        +clone() Shape
    }

    class Circle {
        +center: Point
        +radius: float
        +style: Style
        +move(dx, dy)
        +clone() Circle
    }

    class Rectangle {
        +top_left: Point
        +width: float
        +height: float
        +style: Style
        +move(dx, dy)
        +clone() Rectangle
    }

    class TextLabel {
        +position: Point
        +text: str
        +style: Style
        +move(dx, dy)
        +clone() TextLabel
    }

    class Style {
        +stroke: str
        +fill: str
        +stroke_width: float
        +font_family: str
    }

    class Point {
        +x: float
        +y: float
    }

    class DrawingDocument {
        -_shapes: list~Shape~
        +add(shape)
        +remove(shape)
        +shapes() tuple
        +move_all(dx, dy)
        +save() DocumentMemento
        +restore(memento)
    }

    class DocumentMemento {
        -_shapes: tuple~Shape~
    }

    class History {
        -_undo_stack: list~DocumentMemento~
        -_redo_stack: list~DocumentMemento~
        +checkpoint(document)
        +undo(document)
        +redo(document)
    }

    Shape <|.. Circle
    Shape <|.. Rectangle
    Shape <|.. TextLabel
    Circle o-- Point
    Circle o-- Style
    Rectangle o-- Point
    Rectangle o-- Style
    TextLabel o-- Point
    TextLabel o-- Style
    DrawingDocument o-- Shape
    DocumentMemento o-- Shape : хранит клоны
    DrawingDocument ..> DocumentMemento : save() / restore()
    History o-- DocumentMemento
    History ..> DrawingDocument : checkpoint() / undo() / redo()
```
