class MyEditor:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    @classmethod
    def get_instance(cls):
        return cls()

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self.pshape = []
        self.current = None
        self.shape = None
        self.drawing = False
        self.canvas = None
        self.selected_index = -1
        self.on_add = None

    def set_canvas(self, canvas):
        self.canvas = canvas

    def set_on_add(self, callback):
        self.on_add = callback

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
        if self.on_add is not None:
            self.on_add(self.shape)
        self.shape = None

    def _highlight_box(self, obj):
        pad = 6
        x1 = min(obj.xs1, obj.xs2)
        y1 = min(obj.ys1, obj.ys2)
        x2 = max(obj.xs1, obj.xs2)
        y2 = max(obj.ys1, obj.ys2)
        if obj.key == "ellipse":
            x1 = min(2 * obj.xs1 - obj.xs2, obj.xs2)
            y1 = min(2 * obj.ys1 - obj.ys2, obj.ys2)
            x2 = max(2 * obj.xs1 - obj.xs2, obj.xs2)
            y2 = max(2 * obj.ys1 - obj.ys2, obj.ys2)
        elif obj.key == "cube":
            dx = (obj.xs2 - obj.xs1) // 3
            dy = (obj.ys2 - obj.ys1) // 3
            x1 = min(obj.xs1, obj.xs2, obj.xs1 + dx, obj.xs2 + dx)
            y1 = min(obj.ys1, obj.ys2, obj.ys1 - dy, obj.ys2 - dy)
            x2 = max(obj.xs1, obj.xs2, obj.xs1 + dx, obj.xs2 + dx)
            y2 = max(obj.ys1, obj.ys2, obj.ys1 - dy, obj.ys2 - dy)
        elif obj.key == "lineoo":
            pad = 12
        return x1 - pad, y1 - pad, x2 + pad, y2 + pad

    def on_paint(self):
        if self.canvas is None:
            return
        self.canvas.delete("shape")
        self.canvas.delete("highlight")
        for obj in self.pshape:
            obj.show(self.canvas, rubber=False)
        if 0 <= self.selected_index < len(self.pshape):
            hx1, hy1, hx2, hy2 = self._highlight_box(self.pshape[self.selected_index])
            self.canvas.create_rectangle(
                hx1,
                hy1,
                hx2,
                hy2,
                outline="#dc2626",
                width=2,
                dash=(5, 3),
                tags="highlight",
            )

    def select_index(self, index):
        self.selected_index = index
        self.on_paint()

    def delete_at(self, index):
        if 0 <= index < len(self.pshape):
            del self.pshape[index]
            if self.selected_index == index:
                self.selected_index = -1
            elif self.selected_index > index:
                self.selected_index -= 1
            self.on_paint()
            return True
        return False

    def append_to_file(self, obj, filepath):
        with open(filepath, "a", encoding="utf-8") as f:
            f.write(
                f"{type(obj).__name__}\t{obj.xs1}\t{obj.ys1}\t{obj.xs2}\t{obj.ys2}\n"
            )

    def save_to_file(self, filepath):
        with open(filepath, "w", encoding="utf-8") as f:
            for obj in self.pshape:
                f.write(
                    f"{type(obj).__name__}\t{obj.xs1}\t{obj.ys1}\t{obj.xs2}\t{obj.ys2}\n"
                )

    def load_from_file(self, filepath, class_map):
        loaded = []
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) != 5:
                    continue
                cls_name, x1, y1, x2, y2 = parts
                cls = class_map.get(cls_name)
                if cls is None:
                    continue
                obj = cls()
                obj.set(int(x1), int(y1), int(x2), int(y2))
                loaded.append(obj)
        self.pshape = loaded
        self.selected_index = -1
        self.on_paint()
        return loaded

    def clear(self):
        self.pshape.clear()
        self.selected_index = -1
        self.drawing = False
        self.shape = None
        if self.canvas is not None:
            self.canvas.delete("all")
