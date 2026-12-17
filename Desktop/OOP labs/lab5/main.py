import os
import tkinter as tk
from tkinter import filedialog, messagebox

from my_editor import MyEditor
from my_table import MyTable
from point_shape import PointShape
from line_shape import LineShape
from rect_shape import RectShape
from ellipse_shape import EllipseShape
from lineoo_shape import LineOOShape
from cube_shape import CubeShape
from toolbar import Toolbar

DATA_FILE = "shapes.txt"

SHAPE_CLASSES = [
    PointShape,
    LineShape,
    RectShape,
    EllipseShape,
    LineOOShape,
    CubeShape,
]

CLASS_MAP = {cls.__name__: cls for cls in SHAPE_CLASSES}


class App:
    TITLE = "Lab5 - Графічний редактор"

    def __init__(self, root):
        self.root = root
        self.editor = MyEditor.get_instance()
        self.table = MyTable(
            self.root,
            on_select=self.on_table_select,
            on_delete=self.on_table_delete,
        )
        self.type_var = tk.StringVar(value=PointShape.key)

        self.create_menu()
        self.create_toolbar()
        self.create_canvas()

        self.editor.set_canvas(self.canvas)
        self.editor.set_on_add(self.on_shape_added)
        self.bind_events()
        self.root.protocol("WM_DELETE_WINDOW", self.on_exit)

        self.select(PointShape)
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Новий", command=self.on_file_new)
        file_menu.add_command(label="Завантажити...", command=self.on_file_load)
        file_menu.add_command(label="Зберегти як...", command=self.on_file_save)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.on_exit)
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

        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(
            label="Таблиця об'єктів", command=self.table.toggle
        )
        menubar.add_cascade(label="Вікно", menu=view_menu)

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
        self.canvas.bind("<ButtonPress-1>", self.editor.on_lb_down)
        self.canvas.bind("<B1-Motion>", self.editor.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.editor.on_lb_up)

    def select(self, shape_cls):
        self.editor.start(shape_cls())
        self.type_var.set(shape_cls.key)
        self.toolbar.set_pressed(shape_cls.key)
        self.root.title(f"{self.TITLE} - {shape_cls.name}")

    def on_shape_added(self, obj):
        self.table.add(obj.name, obj.xs1, obj.ys1, obj.xs2, obj.ys2)
        self.editor.append_to_file(obj, DATA_FILE)

    def on_table_select(self, index):
        self.editor.select_index(index)

    def on_table_delete(self, index):
        if self.editor.delete_at(index):
            self.table.remove_at(index)
            self.editor.save_to_file(DATA_FILE)

    def on_init_menu_popup(self):
        if self.editor.current is not None:
            self.type_var.set(self.editor.current.key)

    def on_file_new(self):
        self.editor.clear()
        self.table.clear()
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)

    def on_file_save(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")],
            initialfile=DATA_FILE,
        )
        if path:
            self.editor.save_to_file(path)

    def on_file_load(self):
        path = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if not path:
            return
        loaded = self.editor.load_from_file(path, CLASS_MAP)
        self.table.clear()
        for obj in loaded:
            self.table.add(obj.name, obj.xs1, obj.ys1, obj.xs2, obj.ys2)
        self.editor.save_to_file(DATA_FILE)

    def on_exit(self):
        self.table.close()
        self.root.destroy()

    def on_about(self):
        messagebox.showinfo(
            "Довідка",
            "Лабораторна робота №5\nГрафічний редактор",
        )


def main():
    root = tk.Tk()
    root.geometry("900x600")
    root.minsize(520, 340)
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
