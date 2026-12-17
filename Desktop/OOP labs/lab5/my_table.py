import tkinter as tk
from tkinter import ttk


class MyTable:
    COLUMNS = ("name", "x1", "y1", "x2", "y2")
    HEADERS = {
        "name": "Назва",
        "x1": "x1",
        "y1": "y1",
        "x2": "x2",
        "y2": "y2",
    }
    WIDTHS = {
        "name": 150,
        "x1": 60,
        "y1": 60,
        "x2": 60,
        "y2": 60,
    }

    def __init__(self, parent, on_select=None, on_delete=None):
        self.parent = parent
        self.on_select = on_select
        self.on_delete = on_delete
        self.window = None
        self.tree = None
        self.rows = []

    def is_open(self):
        return self.window is not None and self.window.winfo_exists()

    def toggle(self):
        if self.is_open():
            self.close()
        else:
            self.show()

    def show(self):
        if self.is_open():
            self.window.lift()
            return

        self.window = tk.Toplevel(self.parent)
        self.window.title("Таблиця об'єктів")
        self.window.geometry("420x320")
        self.window.minsize(360, 220)
        self.window.protocol("WM_DELETE_WINDOW", self.close)

        frame = ttk.Frame(self.window, padding=6)
        frame.pack(fill="both", expand=True)

        self.tree = ttk.Treeview(
            frame,
            columns=self.COLUMNS,
            show="headings",
            selectmode="browse",
        )
        for col in self.COLUMNS:
            self.tree.heading(col, text=self.HEADERS[col])
            anchor = "w" if col == "name" else "center"
            self.tree.column(col, width=self.WIDTHS[col], anchor=anchor)

        scrollbar = ttk.Scrollbar(
            frame, orient="vertical", command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self._handle_select)
        self.tree.bind("<Delete>", lambda e: self._handle_delete())

        btn_frame = ttk.Frame(self.window, padding=(6, 0, 6, 6))
        btn_frame.pack(fill="x")

        ttk.Button(
            btn_frame, text="Видалити", command=self._handle_delete
        ).pack(side="left")
        ttk.Button(
            btn_frame, text="Закрити", command=self.close
        ).pack(side="right")

        for row in self.rows:
            self.tree.insert("", "end", values=row)

    def close(self):
        if self.is_open():
            self.window.destroy()
        self.window = None
        self.tree = None

    def add(self, name, x1, y1, x2, y2):
        row = (name, x1, y1, x2, y2)
        self.rows.append(row)
        if self.is_open() and self.tree is not None:
            item = self.tree.insert("", "end", values=row)
            self.tree.see(item)

    def remove_at(self, index):
        if 0 <= index < len(self.rows):
            del self.rows[index]
            if self.is_open() and self.tree is not None:
                children = self.tree.get_children()
                if index < len(children):
                    self.tree.delete(children[index])

    def clear(self):
        self.rows.clear()
        if self.is_open() and self.tree is not None:
            for item in self.tree.get_children():
                self.tree.delete(item)

    def get_selected_index(self):
        if not self.is_open() or self.tree is None:
            return -1
        sel = self.tree.selection()
        if not sel:
            return -1
        children = self.tree.get_children()
        return children.index(sel[0])

    def _handle_select(self, event):
        if self.on_select is not None:
            self.on_select(self.get_selected_index())

    def _handle_delete(self):
        idx = self.get_selected_index()
        if idx >= 0 and self.on_delete is not None:
            self.on_delete(idx)
