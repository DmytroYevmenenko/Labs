from abc import ABC, abstractmethod
import settings


class Shape(ABC):
    name = ""

    def __init__(self):
        self.xs = self.ys = self.xe = self.ye = 0

    def set(self, xs, ys, xe, ye):
        self.xs, self.ys, self.xe, self.ye = xs, ys, xe, ye

    @abstractmethod
    def show(self, canvas, rubber=False):
        pass

    @staticmethod
    def _style(rubber):
        if rubber:
            return {"outline": settings.RUBBER_COLOR, "dash": settings.RUBBER_DASH, "tags": "rubber"}
        return {"outline": "black", "tags": "shape"}


class PointShape(Shape):
    name = "Крапка"

    def show(self, canvas, rubber=False):
        r = 2
        tag = "rubber" if rubber else "shape"
        color = settings.RUBBER_COLOR if rubber else "black"
        canvas.create_oval(self.xe - r, self.ye - r, self.xe + r, self.ye + r,
                           fill=color, outline=color, tags=tag)


class LineShape(Shape):
    name = "Лінія"

    def show(self, canvas, rubber=False):
        if rubber:
            canvas.create_line(self.xs, self.ys, self.xe, self.ye,
                               fill=settings.RUBBER_COLOR, dash=settings.RUBBER_DASH, tags="rubber")
        else:
            canvas.create_line(self.xs, self.ys, self.xe, self.ye, fill="black", tags="shape")


class RectShape(Shape):
    name = "Прямокутник"

    def _corners(self):
        if settings.RECT_CENTER_MODE:
            return 2 * self.xs - self.xe, 2 * self.ys - self.ye, self.xe, self.ye
        return self.xs, self.ys, self.xe, self.ye

    def show(self, canvas, rubber=False):
        x1, y1, x2, y2 = self._corners()
        if rubber:
            canvas.create_rectangle(x1, y1, x2, y2, fill="", **self._style(True))
        else:
            canvas.create_rectangle(x1, y1, x2, y2, fill=settings.RECT_FILL_COLOR, **self._style(False))


class EllipseShape(Shape):
    name = "Еліпс"

    def _corners(self):
        if settings.ELLIPSE_CENTER_MODE:
            return 2 * self.xs - self.xe, 2 * self.ys - self.ye, self.xe, self.ye
        return self.xs, self.ys, self.xe, self.ye

    def show(self, canvas, rubber=False):
        x1, y1, x2, y2 = self._corners()
        if rubber:
            canvas.create_oval(x1, y1, x2, y2, fill="", **self._style(True))
        else:
            canvas.create_oval(x1, y1, x2, y2, fill=settings.ELLIPSE_FILL_COLOR, **self._style(False))
