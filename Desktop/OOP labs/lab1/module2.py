import tkinter as tk
from utils import create_dialog


def Func_MOD2(root):
    result = {"code": 0, "value": ""}

    dlg = create_dialog(root, "Введення тексту", 320, 140)

    tk.Label(dlg, text="Введіть текст:").pack(pady=(12, 4))
    entry = tk.Entry(dlg, width=36)
    entry.pack(padx=20)
    entry.focus_set()

    def on_yes():
        result["value"] = entry.get()
        result["code"] = 1
        dlg.destroy()

    def on_cancel():
        result["code"] = 0
        dlg.destroy()

    btns = tk.Frame(dlg)
    btns.pack(pady=14)
    tk.Button(btns, text="Так", width=10, command=on_yes).pack(side="left", padx=5)
    tk.Button(btns, text="Відміна", width=10, command=on_cancel).pack(side="left", padx=5)

    dlg.bind("<Return>", lambda e: on_yes())
    dlg.protocol("WM_DELETE_WINDOW", on_cancel)
    root.wait_window(dlg)
    return result["code"], result["value"]
