from shape import Shape


class PointShape(Shape):
    key = "point"
    name = "Крапка"
    tip = "Крапка"

    def show(self, canvas, rubber=False):
        if rubber:
            return
        r = 2
        canvas.create_oval(
            self.xs1 - r,
            self.ys1 - r,
            self.xs1 + r,
            self.ys1 + r,
            fill="black",
            outline="black",
            tags=self._tag(rubber),
        )
