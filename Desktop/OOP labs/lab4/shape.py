from abc import ABC, abstractmethod


class Shape(ABC):
    key = ""
    name = ""
    tip = ""
    rubber_color = "blue"
    rubber_dash = (4, 4)

    def __init__(self):
        self.xs1 = 0
        self.ys1 = 0
        self.xs2 = 0
        self.ys2 = 0

    def set(self, x1, y1, x2, y2):
        self.xs1 = x1
        self.ys1 = y1
        self.xs2 = x2
        self.ys2 = y2

    @staticmethod
    def _tag(rubber):
        return "rubber" if rubber else "shape"

    @abstractmethod
    def show(self, canvas, rubber=False):
        pass
