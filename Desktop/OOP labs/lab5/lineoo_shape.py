from line_shape import LineShape
from ellipse_shape import EllipseShape


class LineOOShape(LineShape, EllipseShape):
    key = "lineoo"
    name = "Лінія з кружечками"
    tip = "Лінія з кружечками"
    radius = 8
    circle_fill = "#ffd966"
    stroke_color = "#1f4e79"

    def show(self, canvas, rubber=False):
        x1, y1, x2, y2 = self.xs1, self.ys1, self.xs2, self.ys2
        r = self.radius

        LineShape.show(self, canvas, rubber=rubber, color=self.stroke_color)

        fill = "" if rubber else self.circle_fill
        self.set(x1, y1, x1 + r, y1 + r)
        EllipseShape.show(
            self, canvas, rubber=rubber, outline=self.stroke_color, fill=fill
        )

        self.set(x2, y2, x2 + r, y2 + r)
        EllipseShape.show(
            self, canvas, rubber=rubber, outline=self.stroke_color, fill=fill
        )

        self.set(x1, y1, x2, y2)
