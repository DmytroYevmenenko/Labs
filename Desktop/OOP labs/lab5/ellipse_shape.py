from shape import Shape


class EllipseShape(Shape):
    key = "ellipse"
    name = "Еліпс"
    tip = "Еліпс"

    def _box(self):
        return (
            2 * self.xs1 - self.xs2,
            2 * self.ys1 - self.ys2,
            self.xs2,
            self.ys2,
        )

    def show(self, canvas, rubber=False, outline="black", fill=""):
        x1, y1, x2, y2 = self._box()
        if rubber:
            canvas.create_oval(
                x1,
                y1,
                x2,
                y2,
                outline=self.rubber_color,
                dash=self.rubber_dash,
                fill="",
                tags=self._tag(True),
            )
        else:
            canvas.create_oval(
                x1,
                y1,
                x2,
                y2,
                outline=outline,
                fill=fill,
                tags=self._tag(False),
            )
