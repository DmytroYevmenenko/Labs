import math
import random
import sys
import tkinter as tk
from tkinter import scrolledtext

from ipc import PORT_LAB6, PORT_OBJ2, MessageServer, send_msg


class Object2App:
    def __init__(self, root, manager_port):
        self.root = root
        self.manager_port = manager_port
        self.root.title("Object2 — вектор")
        self.root.geometry("460x290+140+50")
        self.root.minsize(380, 220)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.text = scrolledtext.ScrolledText(
            self.root,
            font=("Consolas", 9),
            background="white",
            foreground="black",
            padx=10,
            pady=8,
        )
        self.text.pack(fill="both", expand=True)

        self.server = MessageServer(PORT_OBJ2, self.root, self.handle_message)
        self.root.after(150, lambda: send_msg(self.manager_port, {"cmd": "obj2_ready"}))

    def handle_message(self, msg):
        cmd = msg.get("cmd")
        if cmd == "generate":
            n = int(msg["n"])
            v_min = float(msg["min"])
            v_max = float(msg["max"])
            self.generate_and_share(n, v_min, v_max)
        elif cmd == "close":
            self.on_close()

    def generate_and_share(self, n, v_min, v_max):
        values = [round(random.uniform(v_min, v_max), 3) for _ in range(n)]
        min_s = f"{int(v_min)}" if v_min.is_integer() else f"{v_min}"
        max_s = f"{int(v_max)}" if v_max.is_integer() else f"{v_max}"

        cols = 4
        rows = math.ceil(n / cols)
        lines = [f"n = {n}, Min = {min_s}, Max = {max_s}", ""]
        for r in range(rows):
            parts = []
            for c in range(cols):
                idx = c * rows + r
                if idx < n:
                    parts.append(f"[{idx:>2}] {values[idx]:>8.3f}")
            lines.append("   ".join(parts))

        self.text.delete("1.0", "end")
        self.text.insert("1.0", "\n".join(lines))

        clip_text = "\n".join(f"{val:.4f}" for val in values)
        self.root.clipboard_clear()
        self.root.clipboard_append(clip_text)
        self.root.update()

        send_msg(self.manager_port, {"cmd": "data_ready", "count": n})

    def on_close(self):
        self.server.stop()
        self.root.destroy()


def main():
    manager_port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT_LAB6
    root = tk.Tk()
    Object2App(root, manager_port)
    root.mainloop()


if __name__ == "__main__":
    main()
