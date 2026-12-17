import tkinter as tk
from tkinter import messagebox
import settings
from shapes import PointShape, LineShape, RectShape, EllipseShape

TITLE = "Lab2 - Графічний редактор"


class Editor:
    def __init__(self, root):
        self.root = root
        root.geometry("700x500")

        self.pcshape = [None] * settings.MAX_OBJECTS
        self.count = 0

        self.current = PointShape
        self.shape = None
        self.drawing = False

        self._build_menu()
        self.canvas = tk.Canvas(root, bg="white", cursor="crosshair")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_motion)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self._update_indicator()

    def _build_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Очистити", command=self.clear)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.root.destroy)
        menubar.add_cascade(label="Файл", menu=file_menu)

        obj_menu = tk.Menu(menubar, tearoff=0)
        obj_menu.add_command(label="Крапка", command=lambda: self.select(PointShape))
        obj_menu.add_command(label="Лінія", command=lambda: self.select(LineShape))
        obj_menu.add_command(label="Прямокутник", command=lambda: self.select(RectShape))
        obj_menu.add_command(label="Еліпс", command=lambda: self.select(EllipseShape))
        menubar.add_cascade(label="Об'єкти", menu=obj_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Про програму", command=self.about)
        menubar.add_cascade(label="Довідка", menu=help_menu)

        self.root.config(menu=menubar)

    def select(self, shape_class):
        self.current = shape_class
        self._update_indicator()

    def _update_indicator(self):
        if settings.SHOW_TOOL_IN_TITLE:
            self.root.title(f"{TITLE} - {self.current.name}")

    def about(self):
        messagebox.showinfo("Довідка", "Графічний редактор")

    def clear(self):
        self.canvas.delete("all")
        self.pcshape = [None] * settings.MAX_OBJECTS
        self.count = 0

    def on_press(self, e):
        if self.count >= settings.MAX_OBJECTS:
            messagebox.showwarning("Увага", f"Масив заповнено ({settings.MAX_OBJECTS} об'єктів)")
            return
        self.shape = self.current()
        self.shape.set(e.x, e.y, e.x, e.y)
        self.drawing = True

    def on_motion(self, e):
        if not self.drawing:
            return
        self.shape.set(self.shape.xs, self.shape.ys, e.x, e.y)
        self.canvas.delete("rubber")
        self.shape.show(self.canvas, rubber=True)

    def on_release(self, e):
        if not self.drawing:
            return
        self.drawing = False
        self.canvas.delete("rubber")
        self.shape.set(self.shape.xs, self.shape.ys, e.x, e.y)
        self.pcshape[self.count] = self.shape
        self.count += 1
        self.shape.show(self.canvas)
        self.shape = None
