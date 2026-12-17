import datetime
import os
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox, scrolledtext

from ipc import PORT_LAB6, PORT_OBJ2, PORT_OBJ3, MessageServer, send_msg

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Lab6App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lab6")
        self.root.geometry("540x310+260+390")
        self.root.minsize(440, 240)
        self.root.protocol("WM_DELETE_WINDOW", self.on_exit)

        self.pending_params = None
        self.obj2_ready = False
        self.obj3_ready = False
        self.started_gen = False

        self.build_menu()
        self.build_ui()
        self.server = MessageServer(PORT_LAB6, self.root, self.handle_message)

    def build_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Вихід", command=self.on_exit)
        menubar.add_cascade(label="Файл", menu=file_menu)

        work_menu = tk.Menu(menubar, tearoff=0)
        work_menu.add_command(label="Виконати роботу", command=self.open_dialog)
        menubar.add_cascade(label="Робота", menu=work_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Про програму", command=self.on_about)
        menubar.add_cascade(label="Довідка", menu=help_menu)

        self.root.config(menu=menubar)

    def build_ui(self):
        self.log_box = scrolledtext.ScrolledText(
            self.root,
            font=("Consolas", 9),
            background="white",
            foreground="black",
            state="disabled",
            padx=8,
            pady=6,
        )
        self.log_box.pack(fill="both", expand=True)

    def log(self, text):
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_box.config(state="normal")
        self.log_box.insert("end", f"{ts}  {text}\n")
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    def open_dialog(self):
        dlg = tk.Toplevel(self.root)
        dlg.title("Параметри вектора")
        dlg.geometry("290x185+340+430")
        dlg.resizable(False, False)
        dlg.transient(self.root)
        dlg.grab_set()

        tk.Label(dlg, text="n (кількість елементів):").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        n_var = tk.StringVar(value="30")
        tk.Entry(dlg, textvariable=n_var, width=12).grid(row=0, column=1, padx=10, pady=8)

        tk.Label(dlg, text="Min:").grid(row=1, column=0, padx=10, pady=8, sticky="w")
        min_var = tk.StringVar(value="-20")
        tk.Entry(dlg, textvariable=min_var, width=12).grid(row=1, column=1, padx=10, pady=8)

        tk.Label(dlg, text="Max:").grid(row=2, column=0, padx=10, pady=8, sticky="w")
        max_var = tk.StringVar(value="80")
        tk.Entry(dlg, textvariable=max_var, width=12).grid(row=2, column=1, padx=10, pady=8)

        def on_ok():
            try:
                n = int(n_var.get())
                v_min = float(min_var.get())
                v_max = float(max_var.get())
                if n <= 0 or v_min >= v_max:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Помилка", "Перевірте коректність параметрів n, Min, Max", parent=dlg)
                return
            dlg.destroy()
            self.run_pipeline(n, v_min, v_max)

        btns = tk.Frame(dlg)
        btns.grid(row=3, column=0, columnspan=2, pady=12)
        tk.Button(btns, text="Виконати", width=10, command=on_ok).pack(side="left", padx=6)
        tk.Button(btns, text="Скасувати", width=10, command=dlg.destroy).pack(side="left", padx=6)

    def run_pipeline(self, n, v_min, v_max):
        self.pending_params = {"n": n, "min": v_min, "max": v_max}
        self.started_gen = False
        min_s = f"{int(v_min)}" if v_min.is_integer() else f"{v_min}"
        max_s = f"{int(v_max)}" if v_max.is_integer() else f"{v_max}"
        self.log(f"Початок сеансу: n = {n}, Min = {min_s}, Max = {max_s}")

        if send_msg(PORT_OBJ2, {"cmd": "ping"}):
            self.obj2_ready = True
            self.log("Object2: програма вже запущена")
        else:
            self.obj2_ready = False
            subprocess.Popen([sys.executable, os.path.join(BASE_DIR, "object2.py"), str(PORT_LAB6)])
            self.log("Object2: програму запущено, очікуємо готовності...")

        if send_msg(PORT_OBJ3, {"cmd": "ping"}):
            self.obj3_ready = True
            self.log("Object3: програма вже запущена")
        else:
            self.obj3_ready = False
            subprocess.Popen([sys.executable, os.path.join(BASE_DIR, "object3.py"), str(PORT_LAB6)])
            self.log("Object3: програму запущено, очікуємо готовності...")

        self._maybe_generate()

    def _maybe_generate(self):
        if self.obj2_ready and self.obj3_ready and self.pending_params and not self.started_gen:
            self.started_gen = True
            p = self.pending_params
            min_s = f"{int(p['min'])}" if p["min"].is_integer() else f"{p['min']}"
            max_s = f"{int(p['max'])}" if p["max"].is_integer() else f"{p['max']}"
            self.log(f"Lab6 -> Object2: GENERATE {p['n']} {min_s} {max_s}")
            send_msg(PORT_OBJ2, {"cmd": "generate", **p})

    def handle_message(self, msg):
        cmd = msg.get("cmd")
        if cmd == "obj2_ready":
            self.obj2_ready = True
            self.log("Object2 -> Lab6: READY")
            self._maybe_generate()
        elif cmd == "obj3_ready":
            self.obj3_ready = True
            self.log("Object3 -> Lab6: READY")
            self._maybe_generate()
        elif cmd == "data_ready":
            count = msg.get("count", 0)
            self.log(f"Object2 -> Lab6: DONE GENERATE {count}")
            self.log("Lab6 -> Object3: PLOT")
            send_msg(PORT_OBJ3, {"cmd": "plot"})
        elif cmd == "plot_done":
            count = msg.get("count", 0)
            self.log(f"Object3 -> Lab6: DONE PLOT {count}")
            self.log("Сеанс завершено успішно")
            self.pending_params = None

    def on_exit(self):
        send_msg(PORT_OBJ2, {"cmd": "close"}, timeout=0.2)
        send_msg(PORT_OBJ3, {"cmd": "close"}, timeout=0.2)
        self.server.stop()
        self.root.destroy()

    def on_about(self):
        messagebox.showinfo("Довідка", "Лабораторна робота №6\nВзаємодія Lab6, Object2 та Object3")
