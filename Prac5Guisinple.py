import tkinter as tk
from tkinter import simpledialog, messagebox

class Queue:
    def __init__(self, size):
        self.queue = []
        self.size = size

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) == self.size

    def enqueue(self, item):
        if self.is_full():
            messagebox.showinfo("Queue", "Queue is Full!")
        else:
            self.queue.append(item)
            output.config(text="Enqueued: " + item)

    def dequeue(self):
        if self.is_empty():
            messagebox.showinfo("Queue", "Queue is Empty!")
        else:
            item = self.queue.pop(0)
            output.config(text="Dequeued: " + item)

    def peek(self):
        if self.is_empty():
            messagebox.showinfo("Queue", "Queue is Empty!")
        else:
            output.config(text="Front: " + self.queue[0])

    def traverse(self):
        if self.is_empty():
            output.config(text="Queue is Empty")
        else:
            output.config(text=" ".join(self.queue))

    def display_list(self):
        if self.is_empty():
            output.config(text="Queue is Empty")
        else:
            output.config(text=str(self.queue))


size = simpledialog.askinteger("Queue", "Enter Queue Size:")
q = Queue(size)

root = tk.Tk()
root.title("Queue GUI")
root.geometry("300x400")

tk.Label(root, text="QUEUE", font=("Arial", 16, "bold")).pack(pady=10)

output = tk.Label(root, text="[]", width=30, height=3, relief="solid")
output.pack(pady=10)

tk.Button(root, text="Enqueue", width=20,
          command=lambda: q.enqueue(simpledialog.askstring("Enqueue", "Enter Item"))).pack(pady=2)

tk.Button(root, text="Dequeue", width=20,
          command=q.dequeue).pack(pady=2)

tk.Button(root, text="Peek", width=20,
          command=q.peek).pack(pady=2)

tk.Button(root, text="Traverse", width=20,
          command=q.traverse).pack(pady=2)

tk.Button(root, text="Display List", width=20,
          command=q.display_list).pack(pady=2)

tk.Button(root, text="Check Empty", width=20,
          command=lambda: output.config(text="Empty" if q.is_empty() else "Not Empty")).pack(pady=2)

tk.Button(root, text="Check Full", width=20,
          command=lambda: output.config(text="Full" if q.is_full() else "Not Full")).pack(pady=2)

tk.Button(root, text="Exit", width=20,
          command=root.destroy).pack(pady=10)

root.mainloop()
