import sys
import tkinter as tk

from ipc import PORT_LAB6, PORT_OBJ3, MessageServer, send_msg


class Object3App:
    def __init__(self, root, manager_port):
        self.root = root
        self.manager_port = manager_port
        self.root.title("Object3 — графік")
        self.root.geometry("490x380+820+320")
        self.root.minsize(380, 280)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.values = []

        self.canvas = tk.Canvas(self.root, background="white")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.draw_plot())

        self.server = MessageServer(PORT_OBJ3, self.root, self.handle_message)
        self.root.after(150, lambda: send_msg(self.manager_port, {"cmd": "obj3_ready"}))

    def handle_message(self, msg):
        cmd = msg.get("cmd")
        if cmd == "plot":
            self.load_and_plot()
        elif cmd == "close":
            self.on_close()

    def load_and_plot(self):
        try:
            raw = self.root.clipboard_get()
        except tk.TclError:
            return

        vals = []
        for token in raw.replace("\t", "\n").splitlines():
            token = token.strip()
            if not token:
                continue
            try:
                vals.append(float(token))
            except ValueError:
                pass

        self.values = vals
        self.draw_plot()
        send_msg(self.manager_port, {"cmd": "plot_done", "count": len(vals)})

    def draw_plot(self):
        c = self.canvas
        c.delete("all")
        w = max(c.winfo_width(), 200)
        h = max(c.winfo_height(), 180)
        pad_l, pad_r, pad_t, pad_b = 46, 24, 20, 34

        if not self.values:
            return

        n = len(self.values)
        x_min, x_max = 0, max(n - 1, 1)
        y_min = min(self.values)
        y_max = max(self.values)
        if y_min == y_max:
            y_min -= 1.0
            y_max += 1.0

        def sx(x):
            return pad_l + (x - x_min) / (x_max - x_min) * (w - pad_l - pad_r)

        def sy(y):
            return h - pad_b - (y - y_min) / (y_max - y_min) * (h - pad_t - pad_b)

        y_zero = sy(0.0) if y_min <= 0.0 <= y_max else h - pad_b

        y_ticks = 5
        for i in range(y_ticks + 1):
            yv = y_min + (y_max - y_min) * i / y_ticks
            py = sy(yv)
            c.create_line(pad_l, py, w - pad_r, py, fill="#e5e7eb")
            c.create_line(pad_l - 4, py, pad_l, py, fill="black")
            label = f"{yv:.0f}" if abs(y_max - y_min) >= 10 else f"{yv:.1f}"
            c.create_text(pad_l - 7, py, text=label, anchor="e", font=("Arial", 8))

        step = 5 if n >= 20 else max(1, n // 6)
        for idx in range(0, n, step):
            px = sx(idx)
            c.create_line(px, pad_t, px, h - pad_b, fill="#e5e7eb")
            c.create_line(px, h - pad_b, px, h - pad_b + 4, fill="black")
            c.create_text(px, h - pad_b + 14, text=str(idx), anchor="n", font=("Arial", 8))

        c.create_line(pad_l, pad_t, pad_l, h - pad_b, width=1.4, fill="black")
        c.create_line(pad_l, y_zero, w - pad_r, y_zero, width=1.4, fill="black")
        c.create_text(w - pad_r + 6, y_zero, text="x", anchor="w", font=("Arial", 9))
        c.create_text(pad_l + 6, pad_t + 2, text="y", anchor="nw", font=("Arial", 9))

        pts = []
        for idx, val in enumerate(self.values):
            pts.extend([sx(idx), sy(val)])
        if len(pts) >= 4:
            c.create_line(*pts, fill="#b91c1c", width=1.7)
        for idx, val in enumerate(self.values):
            px, py = sx(idx), sy(val)
            c.create_oval(px - 2.3, py - 2.3, px + 2.3, py + 2.3, fill="#b91c1c", outline="#b91c1c")

    def on_close(self):
        self.server.stop()
        self.root.destroy()


def main():
    manager_port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT_LAB6
    root = tk.Tk()
    Object3App(root, manager_port)
    root.mainloop()


if __name__ == "__main__":
    main()
