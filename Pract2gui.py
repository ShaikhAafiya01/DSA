import tkinter as tk
from tkinter import messagebox

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.stack:
            return None
        return self.stack.pop()

    def peek(self):
        if not self.stack:
            return None
        return self.stack[-1]


s = Stack()
undo_stack = Stack()


def update():
    listbox.delete(0, tk.END)
    for item in reversed(s.stack):
        listbox.insert(tk.END, item)


def push():
    item = entry.get().strip()

    if item == "":
        messagebox.showwarning("Warning", "Enter an element")
        return

    s.push(item)
    undo_stack.push(item)
    entry.delete(0, tk.END)
    update()


def pop():
    item = s.pop()

    if item is None:
        messagebox.showerror("Error", "Stack is empty")
    else:
        messagebox.showinfo("POP", "Deleted: " + item)

    update()


def peek():
    item = s.peek()

    if item is None:
        messagebox.showinfo("PEEK", "Stack is empty")
    else:
        messagebox.showinfo("PEEK", "Top Element: " + item)


def traversal():
    if not s.stack:
        messagebox.showinfo("Traversal", "Stack is empty")
    else:
        messagebox.showinfo(
            "Traversal",
            " → ".join(reversed(s.stack))
        )


def delimiter():
    expression = entry.get()
    stack = []

    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for ch in expression:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                messagebox.showerror(
                    "Delimiter Matching",
                    "Delimiters are not balanced"
                )
                return

    if not stack:
        messagebox.showinfo(
            "Delimiter Matching",
            "Delimiters are balanced"
        )
    else:
        messagebox.showerror(
            "Delimiter Matching",
            "Delimiters are not balanced"
        )


def prefix_postfix():
    expression = entry.get().split()
    stack = []
    operators = "+-*/^"

    for ch in reversed(expression):
        if ch not in operators:
            stack.append(ch)
        else:
            a = stack.pop()
            b = stack.pop()
            stack.append(a + " " + b + " " + ch)

    if stack:
        messagebox.showinfo(
            "Prefix to Postfix",
            "Postfix: " + stack[0]
        )


def evaluate_postfix():
    expression = entry.get().split()
    stack = []

    try:
        for ch in expression:
            if ch.isdigit():
                stack.append(int(ch))
            else:
                b = stack.pop()
                a = stack.pop()

                if ch == '+':
                    stack.append(a + b)
                elif ch == '-':
                    stack.append(a - b)
                elif ch == '*':
                    stack.append(a * b)
                elif ch == '/':
                    stack.append(a / b)
                elif ch == '^':
                    stack.append(a ** b)

        messagebox.showinfo(
            "Postfix Evaluation",
            "Result: " + str(stack[0])
        )

    except:
        messagebox.showerror(
            "Error",
            "Invalid postfix expression"
        )


def undo():
    item = undo_stack.pop()

    if item is None:
        messagebox.showinfo("Undo", "Nothing to undo")
    else:
        if item in s.stack:
            s.stack.remove(item)
        messagebox.showinfo("Undo", "Undone: " + item)
        update()


root = tk.Tk()
root.title("Stack ADT")
root.geometry("700x650")
root.configure(bg="#0f172a")
root.resizable(False, False)

tk.Label(
    root,
    text="STACK ADT",
    font=("Arial", 30, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=(20, 5))

tk.Label(
    root,
    text="Push • Pop • Peek • Traversal • Applications",
    font=("Arial", 11),
    bg="#0f172a",
    fg="#cbd5e1"
).pack()

entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=35,
    justify="center",
    bg="#1e293b",
    fg="white",
    insertbackground="white"
)
entry.pack(pady=20, ipady=8)

frame1 = tk.Frame(root, bg="#0f172a")
frame1.pack()

buttons = [
    ("PUSH", "#2563eb", push),
    ("POP", "#dc2626", pop),
    ("PEEK", "#9333ea", peek),
    ("TRAVERSAL", "#059669", traversal)
]

for text, color, command in buttons:
    tk.Button(
        frame1,
        text=text,
        command=command,
        width=12,
        bg=color,
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat"
    ).pack(side="left", padx=5)

frame2 = tk.Frame(root, bg="#0f172a")
frame2.pack(pady=10)

buttons2 = [
    ("DELIMITER", "#ea580c", delimiter),
    ("PREFIX → POSTFIX", "#0891b2", prefix_postfix),
    ("EVALUATE", "#16a34a", evaluate_postfix),
    ("UNDO", "#be123c", undo)
]

for text, color, command in buttons2:
    tk.Button(
        frame2,
        text=text,
        command=command,
        width=15,
        bg=color,
        fg="white",
        font=("Arial", 9, "bold"),
        relief="flat"
    ).pack(side="left", padx=4)

tk.Label(
    root,
    text="STACK VISUALIZATION",
    font=("Arial", 15, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=15)

listbox = tk.Listbox(
    root,
    width=40,
    height=10,
    font=("Arial", 14, "bold"),
    bg="#020617",
    fg="#e0f2fe",
    selectbackground="#2563eb",
    justify="center"
)
listbox.pack()

tk.Label(
    root,
    text="TOP ↓",
    font=("Arial", 11, "bold"),
    bg="#0f172a",
    fg="#a78bfa"
).pack(pady=8)

root.mainloop()
