import heapq
import tkinter as tk
from tkinter import ttk, messagebox

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

class AVLTree:
    def insert(self, root, key):
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        root.height = 1 + max(self.height(root.left), self.height(root.right))
        balance = self.balance(root)

        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def left_rotate(self, z):
        y = z.right
        t = y.left

        y.left = z
        z.right = t

        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def right_rotate(self, z):
        y = z.left
        t = y.right

        y.right = z
        z.left = t

        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def height(self, node):
        return node.height if node else 0

    def balance(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def preorder(self, root):
        if not root:
            return []
        return [root.key] + self.preorder(root.left) + self.preorder(root.right)

root = tk.Tk()
root.title("AVL Tree, Heap & Priority Queue")
root.geometry("700x650")
root.resizable(False, False)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="AVL Tree")

tk.Label(tab1, text="Enter Numbers (comma separated)", font=("Arial", 12)).pack(pady=10)

avl_entry = tk.Entry(tab1, width=50)
avl_entry.pack()

avl_result = tk.Text(tab1, height=18, width=70)
avl_result.pack(pady=10)

def build_avl():
    avl_result.delete("1.0", tk.END)

    try:
        values = list(map(int, avl_entry.get().split(",")))
    except:
        messagebox.showerror("Error", "Enter valid integers.")
        return

    tree = AVLTree()
    root_node = None

    for value in values:
        root_node = tree.insert(root_node, value)

    preorder = tree.preorder(root_node)

    avl_result.insert(tk.END, "Inserted Values:\n")
    avl_result.insert(tk.END, str(values))
    avl_result.insert(tk.END, "\n\nPreorder Traversal:\n")
    avl_result.insert(tk.END, str(preorder))

tk.Button(tab1, text="Build AVL Tree", command=build_avl, bg="green", fg="white").pack()

tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Heap")

tk.Label(tab2, text="Enter Numbers (comma separated)", font=("Arial", 12)).pack(pady=10)

heap_entry = tk.Entry(tab2, width=50)
heap_entry.pack()

heap_result = tk.Text(tab2, height=15, width=70)
heap_result.pack(pady=10)

def create_heaps():
    heap_result.delete("1.0", tk.END)

    try:
        data = list(map(int, heap_entry.get().split(",")))
    except:
        messagebox.showerror("Error", "Enter valid integers.")
        return

    min_heap = data.copy()
    heapq.heapify(min_heap)

    max_heap = [-x for x in data]
    heapq.heapify(max_heap)
    max_heap = [-x for x in max_heap]

    heap_result.insert(tk.END, "Original Data:\n")
    heap_result.insert(tk.END, str(data))
    heap_result.insert(tk.END, "\n\nMin Heap:\n")
    heap_result.insert(tk.END, str(min_heap))
    heap_result.insert(tk.END, "\n\nMax Heap:\n")
    heap_result.insert(tk.END, str(max_heap))

tk.Button(tab2, text="Generate Heaps", command=create_heaps, bg="blue", fg="white").pack()

tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Priority Queue")

tasks = []

tk.Label(tab3, text="Task").pack(pady=5)
task_entry = tk.Entry(tab3, width=40)
task_entry.pack()

tk.Label(tab3, text="Priority (1 = Highest)").pack(pady=5)
priority_entry = tk.Entry(tab3, width=10)
priority_entry.pack()

pq_result = tk.Text(tab3, height=15, width=70)
pq_result.pack(pady=10)

def add_task():
    try:
        priority = int(priority_entry.get())
        task = task_entry.get()

        if task == "":
            return

        heapq.heappush(tasks, (priority, task))

        task_entry.delete(0, tk.END)
        priority_entry.delete(0, tk.END)

        messagebox.showinfo("Success", "Task Added")

    except:
        messagebox.showerror("Error", "Invalid Priority")

def process_tasks():
    pq_result.delete("1.0", tk.END)

    if not tasks:
        pq_result.insert(tk.END, "No Tasks Available")
        return

    temp = tasks.copy()

    while temp:
        p, t = heapq.heappop(temp)
        pq_result.insert(tk.END, f"Priority {p} → {t}\n")

tk.Button(tab3, text="Add Task", command=add_task, bg="orange").pack(pady=5)

tk.Button(tab3, text="Process Tasks", command=process_tasks, bg="red", fg="white").pack()

root.mainloop()
