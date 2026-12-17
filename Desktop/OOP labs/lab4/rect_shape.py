from shape import Shape


class RectShape(Shape):
    key = "rect"
    name = "Прямокутник"
    tip = "Прямокутник"
    fill_color = "light blue"

    def show(self, canvas, rubber=False, outline="black", fill=None):
        if rubber:
            canvas.create_rectangle(
                self.xs1,
                self.ys1,
                self.xs2,
                self.ys2,
                outline=self.rubber_color,
                dash=self.rubber_dash,
                fill="",
                tags=self._tag(True),
            )
        else:
            rect_fill = self.fill_color if fill is None else fill
            canvas.create_rectangle(
                self.xs1,
                self.ys1,
                self.xs2,
                self.ys2,
                outline=outline,
                fill=rect_fill,
                tags=self._tag(False),
            )
