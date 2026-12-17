from line_shape import LineShape
from rect_shape import RectShape


class CubeShape(LineShape, RectShape):
    key = "cube"
    name = "Каркас куба"
    tip = "Каркас куба"
    stroke_color = "#2e6b3e"

    def show(self, canvas, rubber=False):
        x1, y1, x2, y2 = self.xs1, self.ys1, self.xs2, self.ys2
        dx = (x2 - x1) // 3
        dy = (y2 - y1) // 3

        self.set(x1, y1, x2, y2)
        RectShape.show(
            self, canvas, rubber=rubber, outline=self.stroke_color, fill=""
        )

        bx1, by1 = x1 + dx, y1 - dy
        bx2, by2 = x2 + dx, y2 - dy
        self.set(bx1, by1, bx2, by2)
        RectShape.show(
            self, canvas, rubber=rubber, outline=self.stroke_color, fill=""
        )

        edges = [
            (x1, y1, bx1, by1),
            (x2, y1, bx2, by1),
            (x1, y2, bx1, by2),
            (x2, y2, bx2, by2),
        ]
        for ex1, ey1, ex2, ey2 in edges:
            self.set(ex1, ey1, ex2, ey2)
            LineShape.show(self, canvas, rubber=rubber, color=self.stroke_color)

        self.set(x1, y1, x2, y2)
