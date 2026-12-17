import tkinter as tk
from module1 import Func_MOD1
from module2 import Func_MOD2


class App:
    def __init__(self, root):
        self.root = root
        root.title("Lab1")
        root.geometry("500x300")

        self.text = "" 

        menubar = tk.Menu(root)
        menubar.add_command(label="Робота1", command=self.work1)
        menubar.add_command(label="Робота2", command=self.work2)
        root.config(menu=menubar)

        self.canvas = tk.Canvas(root, bg="white")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.paint())

    def paint(self):
        """Аналог WM_PAINT + TextOut."""
        self.canvas.delete("all")
        self.canvas.create_text(20, 20, anchor="nw", text=self.text, font=("Arial", 16))

    def work1(self):
        code, value = Func_MOD1(self.root)
        if code:
            self.text = value
            self.paint()

    def work2(self):
        code, value = Func_MOD2(self.root)
        if code:
            self.text = value
            self.paint()


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
