import tkinter as tk

def action_btn():
    label.config(text="Botão clicado ✨")
    print("O botão foi clicado")

window = tk.Tk()
window.title("Example GUI Python")
window.geometry("300x200")

label = tk.Label(window, text="Hello, user!", font=("Arial", 12))
label.pack(pady=20)

btn = tk.Button(window, text="Click here", command=action_btn)
btn.pack()

window.mainloop()
