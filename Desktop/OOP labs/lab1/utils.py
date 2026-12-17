import tkinter as tk


def create_dialog(parent, title, width=300, height=220):
    dlg = tk.Toplevel(parent)
    dlg.title(title)
    dlg.resizable(False, False)
    dlg.transient(parent)

    parent.update_idletasks()
    x = parent.winfo_x() + (parent.winfo_width() - width) // 2
    y = parent.winfo_y() + (parent.winfo_height() - height) // 2
    dlg.geometry(f"{width}x{height}+{x}+{y}")

    dlg.grab_set()
    return dlg
