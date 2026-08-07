import heapq
from collections import Counter
import tkinter as tk
from tkinter import messagebox

class Node:
    def __init__(self, char=None, freq=None):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(frequencies):
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(freq=left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]

def generate_codes(node, prefix="", codebook=None):
    if codebook is None:
        codebook = {}

    if node:
        if node.char is not None:
            codebook[node.char] = prefix if prefix else "0"

        generate_codes(node.left, prefix + "0", codebook)
        generate_codes(node.right, prefix + "1", codebook)

    return codebook

def huffman_encoding(data):
    if not data:
        return "", {}

    frequencies = Counter(data)
    root = build_huffman_tree(frequencies)
    codebook = generate_codes(root)

    encoded_data = ''.join(codebook[ch] for ch in data)

    return encoded_data, codebook

def huffman_decoding(encoded_data, codebook):
    reverse_codebook = {v: k for k, v in codebook.items()}

    decoded = ""
    code = ""

    for bit in encoded_data:
        code += bit
        if code in reverse_codebook:
            decoded += reverse_codebook[code]
            code = ""

    return decoded

def encode_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text.")
        return

    global encoded_data, codebook

    encoded_data, codebook = huffman_encoding(text)
    decoded = huffman_decoding(encoded_data, codebook)

    freq = Counter(text)

    freq_output.config(state="normal")
    freq_output.delete("1.0", tk.END)
    freq_output.insert(tk.END, str(dict(freq)))
    freq_output.config(state="disabled")

    codebook_output.config(state="normal")
    codebook_output.delete("1.0", tk.END)
    for k, v in codebook.items():
        codebook_output.insert(tk.END, f"{k} : {v}\n")
    codebook_output.config(state="disabled")

    encoded_output.config(state="normal")
    encoded_output.delete("1.0", tk.END)
    encoded_output.insert(tk.END, encoded_data)
    encoded_output.config(state="disabled")

    decoded_output.config(state="normal")
    decoded_output.delete("1.0", tk.END)
    decoded_output.insert(tk.END, decoded)
    decoded_output.config(state="disabled")

    if text == decoded:
        status.config(text="✔ Encoding and Decoding Successful", fg="green")
    else:
        status.config(text="✘ Decoding Failed", fg="red")

root = tk.Tk()
root.title("Huffman Coding Visualizer")
root.geometry("750x700")
root.resizable(False, False)

title = tk.Label(root, text="Huffman Coding GUI", font=("Arial", 18, "bold"))
title.pack(pady=10)

tk.Label(root, text="Enter Text:", font=("Arial", 12)).pack(anchor="w", padx=15)

input_text = tk.Text(root, height=4, width=80)
input_text.pack(padx=15)

tk.Button(root, text="Encode & Decode", font=("Arial", 12), bg="royalblue", fg="white", command=encode_text).pack(pady=10)

tk.Label(root, text="Character Frequencies", font=("Arial", 11, "bold")).pack(anchor="w", padx=15)

freq_output = tk.Text(root, height=4, width=80, state="disabled")
freq_output.pack(padx=15)

tk.Label(root, text="Huffman Codebook", font=("Arial", 11, "bold")).pack(anchor="w", padx=15)

codebook_output = tk.Text(root, height=8, width=80, state="disabled")
codebook_output.pack(padx=15)

tk.Label(root, text="Encoded Data", font=("Arial", 11, "bold")).pack(anchor="w", padx=15)

encoded_output = tk.Text(root, height=5, width=80, state="disabled")
encoded_output.pack(padx=15)

tk.Label(root, text="Decoded Data", font=("Arial", 11, "bold")).pack(anchor="w", padx=15)

decoded_output = tk.Text(root, height=4, width=80, state="disabled")
decoded_output.pack(padx=15)

status = tk.Label(root, text="", font=("Arial", 12, "bold"))
status.pack(pady=10)

root.mainloop()
