import sqlite3

BANCO = "estoque.db"

def conectar():
    return sqlite3.connect(BANCO)

def criar_tabela():
    with conectar() as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                categoria TEXT NOT NULL,
                quantidade INTEGER NOT NULL,
                preco REAL NOT NULL
            )
            """
        )
        conexao.commit()

def cadastrar_produto():
    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria: ").strip()
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço: "))

    with conectar() as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO produtos (nome, categoria, quantidade, preco) VALUES (?, ?, ?, ?)",
            (nome, categoria, quantidade, preco),
        )
        conexao.commit()

    print("Produto cadastrado com sucesso.\n")

def listar_produtos():
    with conectar() as conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM produtos ORDER BY id")
        produtos = cursor.fetchall()

    if not produtos:
        print("Nenhum produto cadastrado.\n")
        return

    print("\n--- LISTA DE PRODUTOS ---")
    for produto in produtos:
        print(
            f"ID: {produto[0]} | Nome: {produto[1]} | Categoria: {produto[2]} | "
            f"Quantidade: {produto[3]} | Preço: R$ {produto[4]:.2f}"
        )
    print()

def atualizar_produto():
    id_produto = int(input("Digite o ID do produto que deseja atualizar: "))
    nova_quantidade = int(input("Nova quantidade: "))
    novo_preco = float(input("Novo preço: "))

    with conectar() as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "UPDATE produtos SET quantidade = ?, preco = ? WHERE id = ?",
            (nova_quantidade, novo_preco, id_produto),
        )
        conexao.commit()

    print("Produto atualizado com sucesso.\n")

def remover_produto():
    id_produto = int(input("Digite o ID do produto que deseja remover: "))

    with conectar() as conexao:
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
        conexao.commit()

    print("Produto removido com sucesso.\n")