import tkinter as tk
from utils import create_dialog

GROUPS = ["ІМ-51", "ІМ-52", "ІМ-53", "ІП-51", "ІП-52", "ІС-51", "ІС-52"]


def Func_MOD1(root):
    result = {"code": 0, "value": ""}

    dlg = create_dialog(root, "Вибір групи", 300, 260)

    tk.Label(dlg, text="Оберіть групу:").pack(pady=(10, 4))

    listbox = tk.Listbox(dlg, height=7, exportselection=False)
    for g in GROUPS:                     
        listbox.insert(tk.END, g)
    listbox.pack(padx=20, fill="x")

    def on_yes():
        sel = listbox.curselection()
        if not sel:
            return                        
        result["value"] = listbox.get(sel[0]) 
        result["code"] = 1
        dlg.destroy()

    def on_cancel():
        result["code"] = 0
        dlg.destroy()

    btns = tk.Frame(dlg)
    btns.pack(pady=12)
    tk.Button(btns, text="Так", width=10, command=on_yes).pack(side="left", padx=5)
    tk.Button(btns, text="Відміна", width=10, command=on_cancel).pack(side="left", padx=5)

    dlg.protocol("WM_DELETE_WINDOW", on_cancel)
    root.wait_window(dlg)
    return result["code"], result["value"]
