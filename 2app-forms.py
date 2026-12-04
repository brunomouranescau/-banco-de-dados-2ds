import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk


# --- CONFIGURAÇÃO DO BANCO DE DADOS ---
def inicializar_banco():
    conexao = sqlite3.connect("clientes.db")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL,
            telefone TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()


# --- FUNCIONALIDADES DO FORMULÁRIO ---
def limpar_formulario():
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)
    entry_nome.focus()


def salvar_cliente():
    nome = entry_nome.get().strip()
    email = entry_email.get().strip()
    telefone = entry_telefone.get().strip()

    # Validação de campos obrigatórios
    if not nome or not email or not telefone:
        messagebox.showwarning(
            "Campos Obrigatórios",
            "Por favor, preencha todos os campos (Nome, E-mail e Telefone) antes de salvar.",
        )
        return

    try:
        conexao = sqlite3.connect("clientes.db")
        cursor = conexao.cursor()
        cursor.execute(
            """
            INSERT INTO clientes (nome, email, telefone)
            VALUES (?, ?, ?)
        """,
            (nome, email, telefone),
        )
        conexao.commit()
        conexao.close()

        messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")
        limpar_formulario()

    except sqlite3.Error as erro:
        messagebox.showerror(
            "Erro no Banco de Dados", f"Não foi possível salvar os dados:\n{erro}"
        )


def visualizar_clientes():
    try:
        conexao = sqlite3.connect("clientes.db")
        cursor = conexao.cursor()
        cursor.execute("SELECT id, nome, email, telefone FROM clientes")
        registros = cursor.fetchall()
        conexao.close()

        if not registros:
            messagebox.showinfo(
                "Sem Registros", "Nenhum cliente cadastrado até o momento."
            )
            return

        # Cria uma nova janela secundária para exibir a tabela
        janela_lista = tk.Toplevel(janela)
        janela_lista.title("Clientes Cadastrados")
        janela_lista.geometry("580x320")

        # Tabela (Treeview) para organizar os dados em colunas
        colunas = ("id", "nome", "email", "telefone")
        tabela = ttk.Treeview(janela_lista, columns=colunas, show="headings")

        tabela.heading("id", text="ID")
        tabela.heading("nome", text="Nome")
        tabela.heading("email", text="E-mail")
        tabela.heading("telefone", text="Telefone")

        tabela.column("id", width=45, anchor="center")
        tabela.column("nome", width=180)
        tabela.column("email", width=200)
        tabela.column("telefone", width=120, anchor="center")

        # Barra de rolagem vertical
        scrollbar = ttk.Scrollbar(
            janela_lista, orient=tk.VERTICAL, command=tabela.yview
        )
        tabela.configure(yscrollcommand=scrollbar.set)

        tabela.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)

        # Insere cada cliente retornado do banco na tabela
        for cliente in registros:
            tabela.insert("", tk.END, values=cliente)

    except sqlite3.Error as erro:
        messagebox.showerror(
            "Erro no Banco de Dados", f"Não foi possível consultar os dados:\n{erro}"
        )


# --- INTERFACE GRÁFICA (TKINTER) ---
inicializar_banco()

janela = tk.Tk()
janela.title("Cadastro de Clientes")
janela.geometry("420x240")
janela.resizable(False, False)

# Frame principal para organização e espaçamento
frame = tk.Frame(janela, padx=20, pady=20)
frame.pack(fill=tk.BOTH, expand=True)

# Campo Nome
tk.Label(frame, text="Nome:", font=("Arial", 10)).grid(
    row=0, column=0, sticky="w", pady=5
)
entry_nome = tk.Entry(frame, width=36, font=("Arial", 10))
entry_nome.grid(row=0, column=1, pady=5)

# Campo E-mail
tk.Label(frame, text="E-mail:", font=("Arial", 10)).grid(
    row=1, column=0, sticky="w", pady=5
)
entry_email = tk.Entry(frame, width=36, font=("Arial", 10))
entry_email.grid(row=1, column=1, pady=5)

# Campo Telefone
tk.Label(frame, text="Telefone:", font=("Arial", 10)).grid(
    row=2, column=0, sticky="w", pady=5
)
entry_telefone = tk.Entry(frame, width=36, font=("Arial", 10))
entry_telefone.grid(row=2, column=1, pady=5)

# Frame para os botões
frame_botoes = tk.Frame(frame)
frame_botoes.grid(row=3, column=0, columnspan=2, pady=15)

btn_salvar = tk.Button(
    frame_botoes,
    text="Salvar",
    width=11,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold"),
    command=salvar_cliente,
)
btn_salvar.pack(side=tk.LEFT, padx=5)

btn_limpar = tk.Button(
    frame_botoes,
    text="Limpar",
    width=11,
    bg="#f44336",
    fg="white",
    font=("Arial", 10, "bold"),
    command=limpar_formulario,
)
btn_limpar.pack(side=tk.LEFT, padx=5)

btn_visualizar = tk.Button(
    frame_botoes,
    text="Visualizar",
    width=11,
    bg="#2196F3",
    fg="white",
    font=("Arial", 10, "bold"),
    command=visualizar_clientes,
)
btn_visualizar.pack(side=tk.LEFT, padx=5)

# Coloca o foco inicial no campo Nome
entry_nome.focus()

# Inicia o loop da interface
janela.mainloop()
