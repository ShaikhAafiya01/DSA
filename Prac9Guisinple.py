import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque, defaultdict
import matplotlib.pyplot as plt
import networkx as nx


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:
            self.graph[vertex1].append(vertex2)
            self.graph[vertex2].append(vertex1)

    def bfs_tree(self, start):
        visited = set()
        bfs_tree = defaultdict(list)
        queue = deque([start])
        visited.add(start)

        while queue:
            current = queue.popleft()

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    bfs_tree[current].append(neighbor)
                    queue.append(neighbor)

        return bfs_tree

    def dfs_tree(self, start):
        visited = set()
        dfs_tree = defaultdict(list)

        def dfs(vertex):
            visited.add(vertex)

            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    dfs_tree[vertex].append(neighbor)
                    dfs(neighbor)

        dfs(start)
        return dfs_tree

    def visualize(self, tree, title, tree_color):
        G = nx.Graph(self.graph)
        pos = nx.spring_layout(G)

        plt.figure(figsize=(12, 6))

        plt.subplot(121)
        nx.draw(
            G,
            pos,
            with_labels=True,
            node_color="lightblue",
            edge_color="gray",
            node_size=1000,
            font_size=15,
            font_weight="bold"
        )
        plt.title("Original Graph")

        T = nx.DiGraph(tree)
        pos_tree = nx.spring_layout(T)

        plt.subplot(122)
        nx.draw(
            T,
            pos_tree,
            with_labels=True,
            node_color=tree_color,
            edge_color="blue",
            node_size=1000,
            font_size=15,
            font_weight="bold",
            arrows=True
        )
        plt.title(title)

        plt.show()


def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size

    for value in data:
        hash_index = value % hash_size
        original_index = hash_index

        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size

            if hash_index == original_index:
                return None

        hash_table[hash_index] = value

    return hash_table


class Application:
    def __init__(self, root):
        self.root = root
        self.root.title("Data Structures GUI")
        self.root.geometry("700x600")
        self.root.resizable(False, False)

        self.graph = Graph()

        title = tk.Label(
            root,
            text="Data Structures",
            font=("Arial", 24, "bold"),
            bg="darkblue",
            fg="white",
            pady=15
        )
        title.pack(fill="x")

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.hash_tab = ttk.Frame(notebook)
        self.bfs_tab = ttk.Frame(notebook)
        self.dfs_tab = ttk.Frame(notebook)

        notebook.add(self.hash_tab, text="Hash - Linear Probing")
        notebook.add(self.bfs_tab, text="BFS")
        notebook.add(self.dfs_tab, text="DFS")

        self.create_hash_tab()
        self.create_graph_tabs()

    def create_hash_tab(self):
        tk.Label(
            self.hash_tab,
            text="Hash Table - Linear Probing",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        frame = tk.Frame(self.hash_tab)
        frame.pack(pady=10)

        tk.Label(frame, text="Hash Table Size:").grid(
            row=0, column=0, padx=10, pady=10
        )

        self.hash_size_entry = tk.Entry(frame, width=30)
        self.hash_size_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(frame, text="Data:").grid(
            row=1, column=0, padx=10, pady=10
        )

        self.hash_data_entry = tk.Entry(frame, width=30)
        self.hash_data_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Button(
            self.hash_tab,
            text="Insert",
            width=20,
            bg="darkblue",
            fg="white",
            command=self.run_hash
        ).pack(pady=15)

        self.hash_output = tk.Text(
            self.hash_tab,
            width=60,
            height=15,
            font=("Courier", 11)
        )
        self.hash_output.pack(pady=10)

    def run_hash(self):
        try:
            size = int(self.hash_size_entry.get())
            data = list(map(int, self.hash_data_entry.get().split()))

            if size <= 0:
                messagebox.showerror(
                    "Error",
                    "Hash table size must be greater than 0."
                )
                return

            table = linear_probing_insert(size, data)

            self.hash_output.delete("1.0", tk.END)

            if table is None:
                self.hash_output.insert(
                    tk.END,
                    "Hash table is full!"
                )
                return

            self.hash_output.insert(
                tk.END,
                "Final Hash Table:\n\n"
            )

            for i, value in enumerate(table):
                self.hash_output.insert(
                    tk.END,
                    f"Index {i}: {value}\n"
                )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter valid numbers."
            )

    def create_graph_tabs(self):
        for tab, title in [
            (self.bfs_tab, "Breadth-First Search"),
            (self.dfs_tab, "Depth-First Search")
        ]:
            tk.Label(
                tab,
                text=title,
                font=("Arial", 18, "bold")
            ).pack(pady=15)

        input_frame = tk.Frame(self.bfs_tab)
        input_frame.pack(pady=5)

        tk.Label(
            input_frame,
            text="Vertices:"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.bfs_vertices = tk.Entry(input_frame, width=40)
        self.bfs_vertices.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(
            input_frame,
            text="Edges:"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.bfs_edges = tk.Entry(input_frame, width=40)
        self.bfs_edges.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(
            input_frame,
            text="Start Vertex:"
        ).grid(row=2, column=0, padx=5, pady=5)

        self.bfs_start = tk.Entry(input_frame, width=40)
        self.bfs_start.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(
            self.bfs_tab,
            text="Run BFS",
            width=20,
            bg="green",
            fg="white",
            command=self.run_bfs
        ).pack(pady=10)

        self.bfs_output = tk.Text(
            self.bfs_tab,
            width=60,
            height=12,
            font=("Courier", 11)
        )
        self.bfs_output.pack(pady=5)

        input_frame = tk.Frame(self.dfs_tab)
        input_frame.pack(pady=5)

        tk.Label(
            input_frame,
            text="Vertices:"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.dfs_vertices = tk.Entry(input_frame, width=40)
        self.dfs_vertices.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(
            input_frame,
            text="Edges:"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.dfs_edges = tk.Entry(input_frame, width=40)
        self.dfs_edges.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(
            input_frame,
            text="Start Vertex:"
        ).grid(row=2, column=0, padx=5, pady=5)

        self.dfs_start = tk.Entry(input_frame, width=40)
        self.dfs_start.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(
            self.dfs_tab,
            text="Run DFS",
            width=20,
            bg="purple",
            fg="white",
            command=self.run_dfs
        ).pack(pady=10)

        self.dfs_output = tk.Text(
            self.dfs_tab,
            width=60,
            height=12,
            font=("Courier", 11)
        )
        self.dfs_output.pack(pady=5)

    def create_graph(self, vertices, edges):
        graph = Graph()

        for vertex in vertices.split():
            graph.add_vertex(vertex)

        for edge in edges.split(","):
            parts = edge.strip().split()

            if len(parts) == 2:
                graph.add_edge(parts[0], parts[1])

        return graph

    def run_bfs(self):
        try:
            vertices = self.bfs_vertices.get()
            edges = self.bfs_edges.get()
            start = self.bfs_start.get().strip()

            graph = self.create_graph(vertices, edges)

            if start not in graph.graph:
                messagebox.showerror(
                    "Error",
                    "Start vertex does not exist."
                )
                return

            tree = graph.bfs_tree(start)

            self.bfs_output.delete("1.0", tk.END)

            self.bfs_output.insert(
                tk.END,
                f"Breadth-First Tree starting from {start}:\n\n"
            )

            for vertex in tree:
                self.bfs_output.insert(
                    tk.END,
                    f"{vertex}: {list(tree[vertex])}\n"
                )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def run_dfs(self):
        try:
            vertices = self.dfs_vertices.get()
            edges = self.dfs_edges.get()
            start = self.dfs_start.get().strip()

            graph = self.create_graph(vertices, edges)

            if start not in graph.graph:
                messagebox.showerror(
                    "Error",
                    "Start vertex does not exist."
                )
                return

            tree = graph.dfs_tree(start)

            self.dfs_output.delete("1.0", tk.END)

            self.dfs_output.insert(
                tk.END,
                f"Depth-First Tree starting from {start}:\n\n"
            )

            for vertex in tree:
                self.dfs_output.insert(
                    tk.END,
                    f"{vertex}: {list(tree[vertex])}\n"
                )

            graph.visualize(
                tree,
                "DFS Tree",
                "lightgreen"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))


root = tk.Tk()
app = Application(root)
root.mainloop()
