import tkinter as tk

def press(v):
    
    entry.insert(tk.END, v)

def clear():
    entry.delete(0, tk.END) 

def backspace():
    current = entry.get()
    if current:
        entry.delete(len(current)-1,tk.END)

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)  # clears the screen
        entry.insert(0, result)  # display the result
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid expression")

# main window creation
root = tk.Tk()
root.title("Calculator")
root.configure(bg="lightblue")
root.resizable(False, False)

entry = tk.Entry(
    root,
    width=16,
    font=('Arial', 24),
    bd=0,
    fg='black',
    justify='right'
)
entry.grid(row=0, column=0, columnspan=4, padx=12,pady=12,ipady=10)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

r = 1
c = 0
for b in buttons:
    cmd = calc if b == '=' else lambda x=b: press(x)
    tk.Button(
        root,
        text=b,
        command=cmd,
        font=('Calibri', 14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=6, pady=6)
    c += 1
    if c == 4:
        c = 0
        r += 1

# Clear button spanning full width
tk.Button(
    root,
    text="C",
    command=clear,
    font=('Calibri', 14),
    width=18,
    height=2,
    bg="#ff9500",
    fg="white",
    bd=0
).grid(row=r, column=0, columnspan=2, pady=8)

tk.Button(
    root,
    text="back",
    command=backspace,
    font=('Calibri', 14),
    width=18,
    height=2,
    bg="#ff5500",
    fg="white",
    bd=0
).grid(row=r, column=2, columnspan=2, pady=8)


root.mainloop()
