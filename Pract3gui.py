import tkinter as tk
from tkinter import messagebox

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node

    def delete(self, data):
        if self.head is None:
            return False

        if self.head.data == data:
            self.head = self.head.next
            return True

        temp = self.head

        while temp.next and temp.next.data != data:
            temp = temp.next

        if temp.next is None:
            return False

        temp.next = temp.next.next
        return True

    def display(self):
        result = []
        temp = self.head

        while temp:
            result.append(temp.data)
            temp = temp.next

        return result


linked_list = LinkedList()


def insert():
    data = entry.get().strip()

    if data == "":
        messagebox.showwarning("Warning", "Enter an element")
        return

    linked_list.insert(data)
    entry.delete(0, tk.END)
    update_display()
    messagebox.showinfo("Insert", "Element inserted successfully")


def delete():
    data = entry.get().strip()

    if data == "":
        messagebox.showwarning("Warning", "Enter an element")
        return

    if linked_list.delete(data):
        entry.delete(0, tk.END)
        update_display()
        messagebox.showinfo("Delete", "Element deleted successfully")
    else:
        messagebox.showerror("Error", "Element not found")


def traverse():
    data = linked_list.display()

    if not data:
        messagebox.showinfo("Traversal", "Linked List is empty")
    else:
        messagebox.showinfo(
            "Traversal",
            " → ".join(data) + " → NULL"
        )


def clear():
    linked_list.head = None
    update_display()


def update_display():
    listbox.delete(0, tk.END)

    data = linked_list.display()

    if not data:
        listbox.insert(tk.END, "LIST EMPTY")
    else:
        for item in data:
            listbox.insert(tk.END, item + "  →")


root = tk.Tk()
root.title("Singly Linked List")
root.geometry("650x600")
root.configure(bg="#0f172a")
root.resizable(False, False)

tk.Label(
    root,
    text="SINGLY LINKED LIST",
    font=("Arial", 28, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=(25, 5))

tk.Label(
    root,
    text="Insertion • Deletion • Traversal",
    font=("Arial", 12),
    bg="#0f172a",
    fg="#cbd5e1"
).pack()

entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=30,
    justify="center",
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    relief="flat"
)
entry.pack(pady=25, ipady=8)

button_frame = tk.Frame(root, bg="#0f172a")
button_frame.pack()

tk.Button(
    button_frame,
    text="INSERT",
    command=insert,
    width=12,
    bg="#2563eb",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).grid(row=0, column=0, padx=7)

tk.Button(
    button_frame,
    text="DELETE",
    command=delete,
    width=12,
    bg="#dc2626",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).grid(row=0, column=1, padx=7)

tk.Button(
    button_frame,
    text="TRAVERSE",
    command=traverse,
    width=12,
    bg="#059669",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).grid(row=0, column=2, padx=7)

tk.Button(
    button_frame,
    text="CLEAR",
    command=clear,
    width=12,
    bg="#475569",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).grid(row=0, column=3, padx=7)

tk.Label(
    root,
    text="LINKED LIST",
    font=("Arial", 15, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=25)

listbox = tk.Listbox(
    root,
    width=40,
    height=10,
    font=("Arial", 15, "bold"),
    bg="#020617",
    fg="#e0f2fe",
    selectbackground="#2563eb",
    justify="center"
)
listbox.pack()

tk.Label(
    root,
    text="HEAD →",
    font=("Arial", 11, "bold"),
    bg="#0f172a",
    fg="#a78bfa"
).pack(pady=10)

update_display()

root.mainloop()
