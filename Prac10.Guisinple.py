import tkinter as tk
from tkinter import messagebox

SIZE = 10
hash_table = [None] * SIZE


def insert():
    try:
        key = int(entry.get())
        index = key % SIZE

        if hash_table[index] is None:
            hash_table[index] = key
            messagebox.showinfo("Success", f"{key} inserted at index {index}")
            display()
        else:
            messagebox.showwarning("Error", "Index is already occupied")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")


def delete():
    try:
        key = int(entry.get())
        index = key % SIZE

        if hash_table[index] == key:
            hash_table[index] = None
            messagebox.showinfo("Success", f"{key} deleted")
            display()
        else:
            messagebox.showwarning("Error", "Key not found")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")


def display():
    for widget in table_frame.winfo_children():
        widget.destroy()

    tk.Label(
        table_frame,
        text="Index",
        bg="#ff1493",
        fg="black",
        font=("Arial", 12, "bold"),
        width=12
    ).grid(row=0, column=0)

    tk.Label(
        table_frame,
        text="Value",
        bg="#ff1493",
        fg="black",
        font=("Arial", 12, "bold"),
        width=12
    ).grid(row=0, column=1)

    for i in range(SIZE):
        value = hash_table[i] if hash_table[i] is not None else "Empty"

        tk.Label(
            table_frame,
            text=i,
            bg="#000000",
            fg="#ff69b4",
            font=("Arial", 11),
            width=12
        ).grid(row=i + 1, column=0, padx=1, pady=1)

        tk.Label(
            table_frame,
            text=value,
            bg="#000000",
            fg="#ff69b4",
            font=("Arial", 11),
            width=12
        ).grid(row=i + 1, column=1, padx=1, pady=1)


window = tk.Tk()
window.title("Black & Pink Hash Table")
window.geometry("400x600")
window.configure(bg="#000000")

title = tk.Label(
    window,
    text="HASH TABLE",
    bg="#000000",
    fg="#ff1493",
    font=("Arial", 22, "bold")
)
title.pack(pady=15)

entry = tk.Entry(
    window,
    font=("Arial", 14),
    bg="#222222",
    fg="#ff69b4",
    insertbackground="#ff69b4",
    justify="center"
)
entry.pack(pady=10)

button_frame = tk.Frame(window, bg="#000000")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="INSERT",
    command=insert,
    bg="#ff1493",
    fg="black",
    width=10
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="DELETE",
    command=delete,
    bg="#ff1493",
    fg="black",
    width=10
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="TRAVERSE",
    command=display,
    bg="#ff1493",
    fg="black",
    width=10
).grid(row=0, column=2, padx=5)

table_frame = tk.Frame(window, bg="#000000")
table_frame.pack(pady=15)

display()

window.mainloop()
