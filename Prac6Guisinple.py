import tkinter as tk
from tkinter import messagebox

class PriorityQueue:
    def __init__(self, capacity):
        self.queue = []
        self.capacity = capacity

    def enqueue(self, item, priority):
        if len(self.queue) >= self.capacity:
            return "Queue is Full!"

        self.queue.append((item, priority))
        self.queue.sort(key=lambda x: x[1])
        return f"{item} Added"

    def dequeue(self):
        if not self.queue:
            return "Queue is Empty!"
        return f"Removed: {self.queue.pop(0)[0]}"

    def display(self):
        if not self.queue:
            return "Queue is Empty"
        return "\n".join([f"{item} - Priority {p}" for item, p in self.queue])

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) == self.capacity


# Create Queue
capacity = 5
pq = PriorityQueue(capacity)

# GUI
root = tk.Tk()
root.title("Priority Queue")
root.geometry("400x400")

tk.Label(root, text="Item").pack()
item_entry = tk.Entry(root)
item_entry.pack()

tk.Label(root, text="Priority").pack()
priority_entry = tk.Entry(root)
priority_entry.pack()

output = tk.Text(root, height=10, width=40)
output.pack(pady=10)

def refresh():
    output.delete(1.0, tk.END)
    output.insert(tk.END, pq.display())

def enqueue():
    item = item_entry.get()
    priority = priority_entry.get()

    if item == "" or priority == "":
        messagebox.showerror("Error", "Enter Item and Priority")
        return

    try:
        priority = int(priority)
    except:
        messagebox.showerror("Error", "Priority must be an integer")
        return

    messagebox.showinfo("Result", pq.enqueue(item, priority))
    refresh()

def dequeue():
    messagebox.showinfo("Result", pq.dequeue())
    refresh()

def check_empty():
    if pq.is_empty():
        messagebox.showinfo("Status", "Queue is Empty")
    else:
        messagebox.showinfo("Status", "Queue is Not Empty")

def check_full():
    if pq.is_full():
        messagebox.showinfo("Status", "Queue is Full")
    else:
        messagebox.showinfo("Status", "Queue is Not Full")

tk.Button(root, text="Enqueue", command=enqueue).pack(fill="x")
tk.Button(root, text="Dequeue", command=dequeue).pack(fill="x")
tk.Button(root, text="Display Queue", command=refresh).pack(fill="x")
tk.Button(root, text="Check Empty", command=check_empty).pack(fill="x")
tk.Button(root, text="Check Full", command=check_full).pack(fill="x")
tk.Button(root, text="Exit", command=root.destroy).pack(fill="x")

root.mainloop()
