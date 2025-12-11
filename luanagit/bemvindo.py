import ttkbootstrap as ttk

def abrir_tela_boas_vindas(usuario, retornar, style):
    janela = ttk.Toplevel()
    janela.title("Bem-vindo ✨")
    janela.geometry("320x220")
    janela.configure(bg="#FFF5FA")

    ttk.Label(janela, text=f"✨ Cadastro realizado! ✨\nBem-vindo, {usuario} 💗",
              font=("Comic Sans MS", 15, "bold"),
              background="#FFF5FA", foreground="#D16BA5").pack(pady=30)

    ttk.Button(janela, text="OK 🌸", bootstyle="success", command=lambda: (janela.destroy(), retornar())).pack(pady=10)

    janela.mainloop()