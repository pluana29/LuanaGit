import ttkbootstrap as ttk
from database import verificar_login
from cadastro import abrir_cadastro
from painel import abrir_painel
from bemvindo import abrir_tela_boas_vindas
from ttkbootstrap.dialogs import Messagebox

# Criar Style apenas uma vez
style = ttk.Style()
style.configure(".", background="#FFF5FA", foreground="#D16BA5", font=("Comic Sans MS", 11))

def tela_inicial():
    def logar():
        user = entry_usuario.get()
        senha = entry_senha.get()
        if verificar_login(user, senha):
            janela.destroy()
            abrir_painel(user, style)  # passar style para painel
        else:
            Messagebox.show_error("Erro", "Usuário ou senha incorretos")

    janela = ttk.Window(themename="flatly")
    janela.title("Login ✨")
    janela.geometry("330x320")
    janela.configure(bg="#FFF5FA")

    ttk.Label(janela, text="✨ Login ✨", font=("Comic Sans MS", 20, "bold"),
              background="#FFF5FA", foreground="#D16BA5").pack(pady=15)

    ttk.Label(janela, text="Usuário", font=("Comic Sans MS", 12), background="#FFF5FA").pack()
    entry_usuario = ttk.Entry(janela, width=25, bootstyle="light")
    entry_usuario.pack(pady=5)

    ttk.Label(janela, text="Senha", font=("Comic Sans MS", 12), background="#FFF5FA").pack()
    entry_senha = ttk.Entry(janela, show="*", width=25, bootstyle="light")
    entry_senha.pack(pady=5)

    ttk.Button(janela, text="Entrar 💗", bootstyle="primary", command=logar).pack(pady=15)
    ttk.Button(janela, text="Cadastrar 🌸", bootstyle="success",
               command=lambda: (janela.destroy(), abrir_cadastro(tela_inicial, style))).pack()

    janela.mainloop()


if __name__ == "__main__":
    tela_inicial()