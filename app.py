from document import DrawingDocument
from legacy import export_to_dict, render_text
from memento import History
from models import Circle, Point, Rectangle, Style, TextLabel


def build_demo_document() -> DrawingDocument:
    document = DrawingDocument()

    style_1 = Style(stroke="navy", fill="lightblue", stroke_width=2)
    style_2 = Style(stroke="navy", fill="lightblue", stroke_width=2)

    document.add(Circle(Point(10, 10), 5, style_1))
    document.add(Rectangle(Point(20, 15), 30, 10, style_2))
    document.add(TextLabel(Point(5, 40), "Design Patterns", Style(font_family="serif")))

    return document


def main() -> None:
    document = build_demo_document()
    history = History()

    print("ИСХОДНЫЙ ДОКУМЕНТ")
    print(render_text(document.shapes()))

    template = document.shapes()[0]
    stamp = template.clone()
    stamp.move(0, 25)
    stamp.style.fill = "khaki"
    document.add(stamp)
    print()
    print("PROTOTYPE: КЛОН ШАБЛОНА (смещение + перекраска копии)")
    print(render_text(document.shapes()))
    print(f"стиль оригинала не тронут: fill={template.style.fill}")

    history.checkpoint(document)
    document.move_all(3, 1)
    print()
    print("MEMENTO: CHECKPOINT, ЗАТЕМ move_all(3, 1)")
    print(render_text(document.shapes()))

    history.checkpoint(document)
    document.add(TextLabel(Point(50, 5), "note"))
    print()
    print("MEMENTO: CHECKPOINT, ЗАТЕМ ДОБАВЛЕНИЕ МЕТКИ")
    print(render_text(document.shapes()))

    history.undo(document)
    print()
    print("UNDO: метки нет")
    print(render_text(document.shapes()))

    history.undo(document)
    print()
    print("UNDO: до move_all(3, 1)")
    print(render_text(document.shapes()))

    history.redo(document)
    print()
    print("REDO: move_all(3, 1) снова применён")
    print(render_text(document.shapes()))

    print()
    print("DICT EXPORT")
    print(export_to_dict(document.shapes()))


if __name__ == "__main__":
    main()
