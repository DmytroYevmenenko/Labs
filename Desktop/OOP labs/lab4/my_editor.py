class MyEditor:
    def __init__(self):
        self.pshape = []
        self.current = None
        self.drawing = False
        self.canvas = None

    def __del__(self):
        self.pshape.clear()
        self.current = None

    def set_canvas(self, canvas):
        self.canvas = canvas

    def start(self, shape):
        self.current = shape

    def on_lb_down(self, event):
        if self.current is None or self.canvas is None:
            return
        self.shape = type(self.current)()
        self.shape.set(event.x, event.y, event.x, event.y)
        self.drawing = True

    def on_mouse_move(self, event):
        if not self.drawing or self.canvas is None:
            return
        self.shape.set(self.shape.xs1, self.shape.ys1, event.x, event.y)
        self.canvas.delete("rubber")
        self.shape.show(self.canvas, rubber=True)

    def on_lb_up(self, event):
        if not self.drawing or self.canvas is None:
            return
        self.drawing = False
        self.canvas.delete("rubber")
        self.shape.set(self.shape.xs1, self.shape.ys1, event.x, event.y)
        self.pshape.append(self.shape)
        self.shape.show(self.canvas, rubber=False)
        self.shape = None

    def on_paint(self):
        if self.canvas is None:
            return
        self.canvas.delete("shape")
        for obj in self.pshape:
            obj.show(self.canvas, rubber=False)

    def clear(self):
        self.pshape.clear()
        self.drawing = False
        self.shape = None
        if self.canvas is not None:
            self.canvas.delete("all")
