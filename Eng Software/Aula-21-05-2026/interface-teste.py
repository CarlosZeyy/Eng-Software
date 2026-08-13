import tkinter as tk

root = tk.Tk()
root.title("Tk example")
root.geometry("300x200")

label = tk.Label(root, text="Hello TK")
label.pack(pady=20)

btn = tk.Button(root, text="Click me", command=lambda: label.config(text="Button clicked"))
btn.pack()

root.mainloop()