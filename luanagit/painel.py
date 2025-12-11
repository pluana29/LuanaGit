import ttkbootstrap as ttk
from database import listar_usuarios, excluir_usuario
from ttkbootstrap.dialogs import Messagebox

def abrir_painel(usuario_logado, style):
    janela = ttk.Toplevel()
    janela.title(f"Painel de Gerenciamento - {usuario_logado}")
    janela.geometry("650x450")
    janela.configure(bg="#FFF5FA")

    ttk.Label(janela, text="✨ Painel de Usuários ✨",
              font=("Comic Sans MS", 18, "bold"),
              background="#FFF5FA",
              foreground="#D16BA5").pack(pady=10)

    tree = ttk.Treeview(janela, columns=("ID", "Usuario", "Email", "Status"), show="headings", bootstyle="info")
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    tree.heading("ID", text="ID")
    tree.heading("Usuario", text="Usuário")
    tree.heading("Email", text="Email")
    tree.heading("Status", text="Status")

    def carregar_usuarios():
        for item in tree.get_children():
            tree.delete(item)
        for user in listar_usuarios():
            tree.insert("", "end", values=user)

    carregar_usuarios()

    def deletar():
        selecionado = tree.selection()
        if selecionado:
            user_id = tree.item(selecionado)["values"][0]
            excluir_usuario(user_id)
            carregar_usuarios()
            Messagebox.show_info("Sucesso", "Usuário excluído 💗")

    ttk.Button(janela, text="Excluir Usuário 💔", bootstyle="danger", command=deletar).pack(pady=10)

    janela.mainloop()