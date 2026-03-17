import customtkinter as ctk
import os
import shutil
from tkinter import messagebox

# Configuração visual do sistema
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Limpador de Sistemas - Acadêmico")
        self.geometry("400x240")

        # Rótulo de instrução
        self.label = ctk.CTkLabel(self, text="Clique abaixo para limpar arquivos temporários", font=("Roboto", 14))
        self.label.pack(pady=20)

        # Botão de Limpeza
        self.btn_limpar = ctk.CTkButton(self, text="Iniciar Faxina", command=self.executar_limpeza)
        self.btn_limpar.pack(pady=10)

        # Barra de Status
        self.status_label = ctk.CTkLabel(self, text="Status: Pronto", text_color="gray")
        self.status_label.pack(pady=10)

    def executar_limpeza(self):
        diretorios = [os.environ.get('TEMP'), r'C:\Windows\Temp']
        arquivos_removidos = 0

        for pasta in diretorios:
            if pasta and os.path.exists(pasta):
                for item in os.listdir(pasta):
                    caminho_completo = os.path.join(pasta, item)
                    try:
                        if os.path.isfile(caminho_completo) or os.path.islink(caminho_completo):
                            os.unlink(caminho_completo)
                        elif os.path.isdir(caminho_completo):
                            shutil.rmtree(caminho_completo)
                        arquivos_removidos += 1
                    except:
                        continue # Pula arquivos em uso pelo Windows

        self.status_label.configure(text=f"Sucesso! {arquivos_removidos} itens removidos.", text_color="green")
        messagebox.showinfo("Concluído", "A limpeza foi finalizada com sucesso!")

if __name__ == "__main__":
    app = App()
    app.mainloop()