"""Generate a widget with the real Python backend and render its native Qt card."""
from pathlib import Path
import sys

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQuick import QQuickView
from PySide6.QtTest import QTest

from widgets.backend import make_widget


def main():
    app = QGuiApplication(sys.argv[:1])
    view = QQuickView()
    view.setResizeMode(QQuickView.ResizeMode.SizeRootObjectToView)
    view.resize(480, 320)
    widget = make_widget("metric", "Widget smoke test", {"value": 3, "unit": "checks"},
                         widget_id="native_smoke")
    view.setInitialProperties({"widget": widget})
    source = Path(__file__).resolve().parents[1] / "widgets" / "WidgetCard.qml"
    view.setSource(QUrl.fromLocalFile(str(source)))
    if view.status() != QQuickView.Status.Ready:
        raise RuntimeError("\n".join(err.toString() for err in view.errors()))
    view.show()
    for _ in range(40):
        QTest.qWait(50)
        if view.rootObject().property("generatedView") is not None:
            break
    else:
        raise RuntimeError("GeneratedView was not instantiated")
    image = view.grabWindow()
    if image.isNull() or image.width() < 300 or image.height() < 200:
        raise RuntimeError("No valid native Qt frame captured")
    pixels = {image.pixel(x, y) for x in range(0, image.width(), 8)
              for y in range(0, image.height(), 8)}
    if len(pixels) < 2:
        raise RuntimeError("Captured frame is blank")
    if len(sys.argv) > 1 and not image.save(sys.argv[1]):
        raise RuntimeError("Could not save widget preview")
    print("Generated widget rendered in a native Qt frame")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
