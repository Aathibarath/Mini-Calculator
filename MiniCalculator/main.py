# Mini Calculator - main.py
import tkinter as tk

def add_digit(d):
    entry.insert(tk.END, str(d))

def add_op(op):
    entry.insert(tk.END, op)

def clear():
    entry.delete(0, tk.END)

def calculate():
    expr = entry.get()
    try:
        # safe eval for basic ops
        result = eval(expr, {"__builtins__": None}, {})
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

root = tk.Tk()
root.title("Mini Calculator")
root.resizable(False, False)

entry = tk.Entry(root, width=20, font=("Arial", 18), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

buttons = [
    ('7', lambda: add_digit(7)), ('8', lambda: add_digit(8)), ('9', lambda: add_digit(9)), ('/', lambda: add_op('/')),
    ('4', lambda: add_digit(4)), ('5', lambda: add_digit(5)), ('6', lambda: add_digit(6)), ('*', lambda: add_op('*')),
    ('1', lambda: add_digit(1)), ('2', lambda: add_digit(2)), ('3', lambda: add_digit(3)), ('-', lambda: add_op('-')),
    ('0', lambda: add_digit(0)), ('.', lambda: add_op('.')),     ('=', calculate),               ('+', lambda: add_op('+')),
]

r = 1
c = 0
for (text, cmd) in buttons:
    tk.Button(root, text=text, width=5, height=2, command=cmd).grid(row=r, column=c, padx=3, pady=3)
    c += 1
    if c > 3:
        c = 0
        r += 1

tk.Button(root, text="C", width=22, command=clear).grid(row=r+1, column=0, columnspan=4, padx=3, pady=8)

root.mainloop()
