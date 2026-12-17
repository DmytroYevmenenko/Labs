from shape import Shape


class LineShape(Shape):
    key = "line"
    name = "Лінія"
    tip = "Лінія"

    def show(self, canvas, rubber=False, color="black"):
        if rubber:
            canvas.create_line(
                self.xs1,
                self.ys1,
                self.xs2,
                self.ys2,
                fill=self.rubber_color,
                dash=self.rubber_dash,
                tags=self._tag(True),
            )
        else:
            canvas.create_line(
                self.xs1,
                self.ys1,
                self.xs2,
                self.ys2,
                fill=color,
                tags=self._tag(False),
            )
