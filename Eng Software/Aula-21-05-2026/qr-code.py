# pyright: reportMissingImports=false
import tkinter as tk
from tkinter import messagebox
import qrcode

def generate_qr_code():
    url = website_entry.get()

    if len(url) == 0:
        messagebox.showinfo(
            title="Error!",
            message="Insira uma URL valida"
        )
    else:
        option_selected = messagebox.askokcancel(
            title=url,
            message=f"O endereço URL é: \n"
                    f"Endereço: {url} \n"
                    f"Pronto"
        )

        if option_selected:
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(url)
            qr.make(fit=True)
            img = qr.make_image(fill_color='black', back_color='white')
            img.save('qrExport.png')
            messagebox.showinfo(
                title="Sucesso!",
                message="QR Code gerado como 'qrExport.png'"
            )

# Criar janela principal
window = tk.Tk()
window.title("Gerador de QR Code")
window.geometry("400x200")

# Label
label = tk.Label(window, text="Digite a URL:", font=("Arial", 12))
label.pack(pady=10)

# Campo de entrada
website_entry = tk.Entry(window, width=40, font=("Arial", 11))
website_entry.pack(pady=5)

# Botão para gerar QR Code
button = tk.Button(window, text="Gerar QR Code", command=generate_qr_code,
                   bg="blue", fg="white", font=("Arial", 12), padx=20, pady=10)
button.pack(pady=20)

# Rodar a aplicação
window.mainloop()
