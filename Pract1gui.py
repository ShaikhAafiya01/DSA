import tkinter as tk
from tkinter import messagebox

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        return self.stack[-1]

    def display(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        return str(self.stack)


s = Stack()

def push():
    item = entry.get()

    if item == "":
        messagebox.showwarning("Warning", "Enter an element")
    else:
        s.push(item)
        entry.delete(0, tk.END)
        messagebox.showinfo("Push", "Element pushed")
        show_stack()

def pop():
    result = s.pop()
    messagebox.showinfo("Pop", "Popped: " + result)
    show_stack()

def peek():
    result = s.peek()
    messagebox.showinfo("Peek", "Top element: " + result)

def display():
    result = s.display()
    messagebox.showinfo("Display", "Stack: " + result)

def clear():
    s.stack.clear()
    show_stack()

def show_stack():
    listbox.delete(0, tk.END)

    for item in reversed(s.stack):
        listbox.insert(tk.END, item)


root = tk.Tk()
root.title("Stack ADT")
root.geometry("500x550")
root.configure(bg="#1e293b")

title = tk.Label(
    root,
    text="STACK ADT",
    font=("Arial", 28, "bold"),
    bg="#1e293b",
    fg="#38bdf8"
)
title.pack(pady=20)

label = tk.Label(
    root,
    text="Enter Element",
    font=("Arial", 13, "bold"),
    bg="#1e293b",
    fg="white"
)
label.pack()

entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=25,
    justify="center"
)
entry.pack(pady=10)

button_frame = tk.Frame(root, bg="#1e293b")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="PUSH",
    width=10,
    bg="#2563eb",
    fg="white",
    command=push
).grid(row=0, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="POP",
    width=10,
    bg="#dc2626",
    fg="white",
    command=pop
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    button_frame,
    text="PEEK",
    width=10,
    bg="#9333ea",
    fg="white",
    command=peek
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="DISPLAY",
    width=10,
    bg="#059669",
    fg="white",
    command=display
).grid(row=1, column=1, padx=5, pady=5)

tk.Button(
    root,
    text="CLEAR",
    width=15,
    bg="#475569",
    fg="white",
    command=clear
).pack(pady=10)

tk.Label(
    root,
    text="Stack (Top → Bottom)",
    font=("Arial", 14, "bold"),
    bg="#1e293b",
    fg="#38bdf8"
).pack(pady=10)

listbox = tk.Listbox(
    root,
    width=30,
    height=10,
    font=("Arial", 14),
    bg="#0f172a",
    fg="white",
    selectbackground="#2563eb",
    justify="center"
)
listbox.pack(pady=10)

root.mainloop()
