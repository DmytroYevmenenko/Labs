import tkinter as tk


class Tooltip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.window = None
        self.job = None
        widget.bind("<Enter>", self.on_enter, add="+")
        widget.bind("<Leave>", self.on_leave, add="+")
        widget.bind("<ButtonPress>", self.on_leave, add="+")

    def on_enter(self, event):
        self.job = self.widget.after(500, self.show)

    def on_leave(self, event):
        if self.job:
            self.widget.after_cancel(self.job)
            self.job = None
        if self.window:
            self.window.destroy()
            self.window = None

    def show(self):
        x = self.widget.winfo_rootx() + 4
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.window = tk.Toplevel(self.widget)
        self.window.wm_overrideredirect(True)
        self.window.wm_geometry(f"+{x}+{y}")
        label = tk.Label(
            self.window,
            text=self.text,
            background="#ffffe1",
            relief="solid",
            borderwidth=1,
            padx=6,
            pady=2,
        )
        label.pack()


class ToolButton(tk.Canvas):
    SIZE = 44
    BG = "#eef1f6"
    HOVER = "#dde5f3"
    PRESSED = "#c9dcff"
    BORDER = "#8fb0f0"

    def __init__(self, master, key, command):
        super().__init__(
            master,
            width=self.SIZE,
            height=self.SIZE,
            bg=self.BG,
            highlightthickness=0,
            cursor="hand2",
        )
        self.key = key
        self.command = command
        self.active = False
        self.hover = False
        self.render()
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<ButtonRelease-1>", self.on_click)

    def on_enter(self, event):
        self.hover = True
        self.render()

    def on_leave(self, event):
        self.hover = False
        self.render()

    def on_click(self, event):
        self.command()

    def set_active(self, active):
        self.active = active
        self.render()

    def round_rect(self, x1, y1, x2, y2, r, **options):
        points = [
            x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
            x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
            x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
        ]
        return self.create_polygon(points, smooth=True, **options)

    def render(self):
        self.delete("all")
        if self.active:
            self.round_rect(
                2, 2, self.SIZE - 2, self.SIZE - 2, 8,
                fill=self.PRESSED, outline=self.BORDER,
            )
        elif self.hover:
            self.round_rect(
                2, 2, self.SIZE - 2, self.SIZE - 2, 8,
                fill=self.HOVER, outline="",
            )
        getattr(self, "icon_" + self.key)()

    def icon_point(self):
        self.create_oval(18, 18, 26, 26, fill="black", outline="black")

    def icon_line(self):
        self.create_line(12, 32, 32, 12, width=2, fill="black")

    def icon_rect(self):
        self.create_rectangle(
            10, 13, 34, 31, fill="light blue", outline="black", width=1.5
        )

    def icon_ellipse(self):
        self.create_oval(
            8, 13, 36, 31, fill="white", outline="black", width=1.5
        )

    def icon_lineoo(self):
        self.create_line(13, 31, 31, 13, width=2, fill="#1f4e79")
        self.create_oval(9, 27, 17, 35, fill="#ffd966", outline="#1f4e79", width=1.5)
        self.create_oval(27, 9, 35, 17, fill="#ffd966", outline="#1f4e79", width=1.5)

    def icon_cube(self):
        c = "#2e6b3e"
        self.create_rectangle(9, 17, 27, 35, outline=c, width=1.5)
        self.create_rectangle(17, 9, 35, 27, outline=c, width=1.5)
        self.create_line(9, 17, 17, 9, fill=c, width=1.5)
        self.create_line(27, 17, 35, 9, fill=c, width=1.5)
        self.create_line(9, 35, 17, 27, fill=c, width=1.5)
        self.create_line(27, 35, 35, 27, fill=c, width=1.5)


class Toolbar(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=ToolButton.BG, padx=8, pady=6)
        self.buttons = {}

    def add_button(self, key, tip, command):
        button = ToolButton(self, key, command)
        button.pack(side="left", padx=2)
        Tooltip(button, tip)
        self.buttons[key] = button

    def set_pressed(self, key):
        for k, button in self.buttons.items():
            button.set_active(k == key)
