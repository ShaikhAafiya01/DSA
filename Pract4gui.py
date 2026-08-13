import tkinter as tk
from tkinter import messagebox
from colorama import Fore, init

init(autoreset=True)


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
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
            new_node.prev = temp

        print(Fore.GREEN + "Element inserted")

    def delete(self, data):
        temp = self.head

        while temp and temp.data != data:
            temp = temp.next

        if temp is None:
            return False

        if temp.prev:
            temp.prev.next = temp.next
        else:
            self.head = temp.next

        if temp.next:
            temp.next.prev = temp.prev

        print(Fore.RED + "Element deleted")
        return True

    def forward(self):
        result = []
        temp = self.head

        while temp:
            result.append(str(temp.data))
            temp = temp.next

        return result

    def backward(self):
        result = []

        if self.head is None:
            return result

        temp = self.head

        while temp.next:
            temp = temp.next

        while temp:
            result.append(str(temp.data))
            temp = temp.prev

        return result


dll = DoublyLinkedList()


def insert():
    data = entry.get().strip()

    if data == "":
        messagebox.showwarning("Warning", "Enter an element")
        return

    dll.insert(data)
    entry.delete(0, tk.END)
    display_forward()


def delete():
    data = entry.get().strip()

    if data == "":
        messagebox.showwarning("Warning", "Enter an element")
        return

    if dll.delete(data):
        messagebox.showinfo("Delete", "Element deleted")
        entry.delete(0, tk.END)
        display_forward()
    else:
        messagebox.showerror("Error", "Element not found")


def forward():
    result = dll.forward()

    if result:
        messagebox.showinfo(
            "Forward Traversal",
            " <-> ".join(result) + " <-> NULL"
        )
    else:
        messagebox.showinfo("Forward Traversal", "List is empty")


def backward():
    result = dll.backward()

    if result:
        messagebox.showinfo(
            "Backward Traversal",
            "NULL <-> " + " <-> ".join(result)
        )
    else:
        messagebox.showinfo("Backward Traversal", "List is empty")


def display_forward():
    listbox.delete(0, tk.END)

    result = dll.forward()

    if not result:
        listbox.insert(tk.END, "LIST EMPTY")
    else:
        listbox.insert(
            tk.END,
            "  <->  ".join(result)
        )


def clear():
    dll.head = None
    listbox.delete(0, tk.END)
    listbox.insert(tk.END, "LIST EMPTY")


root = tk.Tk()
root.title("Doubly Linked List")
root.geometry("700x600")
root.configure(bg="#0f172a")
root.resizable(False, False)

tk.Label(
    root,
    text="DOUBLY LINKED LIST",
    font=("Arial", 28, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=(25, 5))

tk.Label(
    root,
    text="Insertion • Deletion • Forward • Backward",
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

button_frame = tk.Frame(
    root,
    bg="#0f172a"
)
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
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="DELETE",
    command=delete,
    width=12,
    bg="#dc2626",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="FORWARD",
    command=forward,
    width=12,
    bg="#059669",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="BACKWARD",
    command=backward,
    width=12,
    bg="#9333ea",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).grid(row=0, column=3, padx=5)

tk.Button(
    root,
    text="CLEAR",
    command=clear,
    width=15,
    bg="#475569",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).pack(pady=15)

tk.Label(
    root,
    text="LINKED LIST",
    font=("Arial", 15, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(pady=10)

listbox = tk.Listbox(
    root,
    width=55,
    height=8,
    font=("Arial", 15, "bold"),
    bg="#020617",
    fg="#e0f2fe",
    selectbackground="#2563eb",
    justify="center"
)
listbox.pack(pady=10)

tk.Label(
    root,
    text="NULL  ←  PREV  |  NEXT  →  NULL",
    font=("Arial", 11, "bold"),
    bg="#0f172a",
    fg="#a78bfa"
).pack(pady=10)

display_forward()

root.mainloop()
