import tkinter as tk
import math

# Safe Eval
allowed_names = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "sqrt": math.sqrt,
    "log": math.log,
    "pi": math.pi
}

def safe_eval(expr):
    return eval(expr, {"__builtins__": None}, allowed_names)

# Functions
def on_click(value):
    if value == "C":
        screen_var.set("")
    elif value == "=":
        try:
            result = safe_eval(screen_var.get())
            history.insert(tk.END, f"{screen_var.get()} = {result}\n")
            screen_var.set(str(result))
        except:
            screen_var.set("Error")
    else:
        screen_var.set(screen_var.get() + value)

def key_input(event):
    if event.char in "0123456789+-*/().":
        on_click(event.char)
    elif event.char == "\r":
        on_click("=")
    elif event.char == "\x08":
        screen_var.set(screen_var.get()[:-1])

# Window 
root = tk.Tk()
root.title("Modern Scientific Calculator")
root.geometry("500x500")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# Screen 
screen_var = tk.StringVar()
screen = tk.Entry(
    root,
    textvariable=screen_var,
    font=("Consolas", 22),
    bg="#252526",
    fg="white",
    insertbackground="white",
    bd=10,
    relief=tk.FLAT,
    justify="right"
)
screen.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=10, pady=10)

# Buttons 
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3), ("sqrt(",1,4),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3), ("log(",2,4),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3), ("pi",3,4),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3), ("C",4,4),
    ("sin(",5,0), ("cos(",5,1), ("tan(",5,2), ("(",5,3), (")",5,4),
]

for text, row, col in buttons:
    btn = tk.Button(
        root,
        text=text,
        font=("Segoe UI", 14),
        bg="#3c3c3c",
        fg="white",
        activebackground="#007acc",
        activeforeground="white",
        bd=0,
        height=2,
        command=lambda t=text: on_click(t)
    )
    btn.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)

# History Panel 
history = tk.Text(
    root,
    width=20,
    bg="#111111",
    fg="lime",
    font=("Consolas", 10)
)
history.grid(row=1, column=5, rowspan=5, sticky="nsew", padx=5)

history.insert(tk.END, "History:\n")

# Grid Config 
for i in range(6):
    root.rowconfigure(i, weight=1)
for j in range(6):
    root.columnconfigure(j, weight=1)

# Keyboard Bind 
root.bind("<Key>", key_input)

root.mainloop()
