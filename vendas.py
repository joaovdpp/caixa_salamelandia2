import sqlite3 
BANCO = "estoque.db"

def conectar():
    return sqlite3.connect(BANCO)

def listar_produtos_clientes():
    with conectar() as conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT codigo, nome,  FROM produtos ORDER BY ASC")
        produtos = cursor.fetchall()

    if not produtos:
        print("Nenhum produto cadastrado.\n")
        return

    print("\n--- LISTA DE PRODUTOS ---")
    for produto in produtos:
        print(
            f"ID: {produto[0]} | Nome: {produto[1]} | Categoria: {produto[2]} | "
            f"Quantidade: {produto[3]} | Preço: R$ {produto[4]:.2f}")