import ttkbootstrap as ttk
from database import criar_usuario
from bemvindo import abrir_tela_boas_vindas
from ttkbootstrap.dialogs import Messagebox
import sqlite3

def abrir_cadastro(retornar, style):
    def cadastrar():
        user = entry_usuario.get()
        senha = entry_senha.get()
        email = entry_email.get()

        if not user or not senha or not email:
            Messagebox.show_warning("Erro", "Preencha todos os campos")
            return

        try:
            criar_usuario(user, senha, email)
            janela.destroy()
            abrir_tela_boas_vindas(user, retornar, style)
        except sqlite3.IntegrityError:
            Messagebox.show_error("Erro", "Usuário já existe")

    janela = ttk.Toplevel()
    janela.title("Cadastro 🌸")
    janela.geometry("330x350")
    janela.configure(bg="#FFF5FA")

    ttk.Label(janela, text="🌸 Cadastro 🌸", font=("Comic Sans MS", 20, "bold"),
              background="#FFF5FA", foreground="#D16BA5").pack(pady=15)

    ttk.Label(janela, text="Usuário", font=("Comic Sans MS", 12), background="#FFF5FA").pack()
    entry_usuario = ttk.Entry(janela, width=25, bootstyle="light")
    entry_usuario.pack(pady=4)

    ttk.Label(janela, text="Senha", font=("Comic Sans MS", 12), background="#FFF5FA").pack()
    entry_senha = ttk.Entry(janela, show="*", width=25, bootstyle="light")
    entry_senha.pack(pady=4)

    ttk.Label(janela, text="Email", font=("Comic Sans MS", 12), background="#FFF5FA").pack()
    entry_email = ttk.Entry(janela, width=25, bootstyle="light")
    entry_email.pack(pady=4)

    ttk.Button(janela, text="Cadastrar 💗", bootstyle="success", command=cadastrar).pack(pady=15)

    janela.mainloop()