import tkinter as tk
from tkinter import messagebox

from my_editor import MyEditor
from point_shape import PointShape
from line_shape import LineShape
from rect_shape import RectShape
from ellipse_shape import EllipseShape
from lineoo_shape import LineOOShape
from cube_shape import CubeShape
from toolbar import Toolbar

ED = MyEditor()

SHAPE_CLASSES = [
    PointShape,
    LineShape,
    RectShape,
    EllipseShape,
    LineOOShape,
    CubeShape,
]


class App:
    TITLE = "Lab4 - Графічний редактор"

    def __init__(self, root):
        self.root = root
        self.type_var = tk.StringVar(value=PointShape.key)
        self.create_menu()
        self.create_toolbar()
        self.create_canvas()
        ED.set_canvas(self.canvas)
        self.bind_events()
        self.select(PointShape)

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Новий", command=self.on_file_new)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.root.destroy)
        menubar.add_cascade(label="Файл", menu=file_menu)

        self.objects_menu = tk.Menu(
            menubar, tearoff=0, postcommand=self.on_init_menu_popup
        )
        for cls in SHAPE_CLASSES:
            self.objects_menu.add_radiobutton(
                label=cls.name,
                variable=self.type_var,
                value=cls.key,
                command=lambda c=cls: self.select(c),
            )
        menubar.add_cascade(label="Об'єкти", menu=self.objects_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Про програму", command=self.on_about)
        menubar.add_cascade(label="Довідка", menu=help_menu)

        self.root.config(menu=menubar)

    def create_toolbar(self):
        self.toolbar = Toolbar(self.root)
        self.toolbar.pack(side="top", fill="x")
        tk.Frame(self.root, height=1, bg="#c9d0dc").pack(side="top", fill="x")
        for cls in SHAPE_CLASSES:
            self.toolbar.add_button(
                cls.key,
                cls.tip,
                lambda c=cls: self.select(c),
            )

    def create_canvas(self):
        self.canvas = tk.Canvas(self.root, background="white", cursor="crosshair")
        self.canvas.pack(side="top", fill="both", expand=True)

    def bind_events(self):
        self.canvas.bind("<ButtonPress-1>", ED.on_lb_down)
        self.canvas.bind("<B1-Motion>", ED.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", ED.on_lb_up)

    def select(self, shape_cls):
        ED.start(shape_cls())
        self.type_var.set(shape_cls.key)
        self.toolbar.set_pressed(shape_cls.key)
        self.root.title(f"{self.TITLE} - {shape_cls.name}")

    def on_init_menu_popup(self):
        if ED.current is not None:
            self.type_var.set(ED.current.key)

    def on_file_new(self):
        ED.clear()

    def on_about(self):
        messagebox.showinfo(
            "Довідка",
            "Лабораторна робота №4\nГрафічний редактор",
        )


def main():
    root = tk.Tk()
    root.geometry("900x600")
    root.minsize(520, 340)
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
