import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Example of Table")
window.geometry("400x200")

columnsLabel = ("Name", "Age")
table = ttk.Treeview(window, columns=columnsLabel, show='headings')
table.heading("Name", text='Name')
table.heading("Age", text='Age')

table.insert("", tk.END, values=("Ana", 28))
table.insert("", tk.END, values=("Bruno", 35))
table.insert("", tk.END, values=("Carla", 22))

table.pack(expand=True, fill=tk.BOTH)

window.mainloop()