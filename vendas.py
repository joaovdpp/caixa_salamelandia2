
import sqlite3
from pathlib import Path


CAMINHO_BANCO = Path(__file__).resolve().parent / "estoque.db"


def conectar():
    return sqlite3.connect(CAMINHO_BANCO)


def iniciar_pedido():
    carrinho = []

    while True:
        print("\n========== SALAMELÂNDIA - CAIXA ==========")
        print("1 - Consultar produtos disponíveis")
        print("2 - Adicionar produto ao carrinho")
        print("3 - Visualizar carrinho")
        print("4 - Remover produto do carrinho")
        print("5 - Finalizar pagamento")
        print("6 - Cancelar pedido")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            listar_produtos_disponiveis()

        elif opcao == "2":
            adicionar_produto(carrinho)

        elif opcao == "3":
            mostrar_carrinho(carrinho)

        elif opcao == "4":
            remover_produto(carrinho)

        elif opcao == "5":
            if pagar_pedido(carrinho):
                break

        elif opcao == "6":
            print("Pedido cancelado.")
            break

        else:
            print("Opção inválida.")


def listar_produtos_disponiveis():
    conn = None

    try:
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT codigo, nome, preco, quantidade
            FROM produtos
            WHERE ativo = 1 AND quantidade > 0
            ORDER BY nome
        """)

        produtos = cursor.fetchall()

        print("\n========== PRODUTOS DISPONÍVEIS ==========")

        if not produtos:
            print("Nenhum produto disponível no estoque.")
            return

        for codigo, nome, preco, estoque in produtos:
            print(f"\nCódigo: {codigo}")
            print(f"Nome: {nome}")
            print(f"Preço: R$ {preco:.2f}/kg")
            print(f"Estoque: {estoque:.3f} kg")
            print("----------------------------------------")

    except sqlite3.Error as erro:
        print(f"Erro ao consultar produtos: {erro}")

    finally:
        if conn:
            conn.close()


def adicionar_produto(carrinho):
    codigo = input("Digite o código do produto: ").strip()

    conn = None

    try:
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, codigo, nome, quantidade, preco
            FROM produtos
            WHERE codigo = ? AND ativo = 1
        """, (codigo,))

        produto = cursor.fetchone()

        if produto is None:
            print("Produto não encontrado.")
            return

        id_produto, codigo, nome, estoque, preco = produto

        print(f"\nProduto: {nome}")
        print(f"Código: {codigo}")
        print(f"Preço: R$ {preco:.2f}/kg")
        print(f"Estoque disponível: {estoque:.3f} kg")

        quantidade = float(
            input("\nQuantidade desejada em kg: ").replace(",", ".")
        )

        if quantidade <= 0:
            print("A quantidade deve ser maior que zero.")
            return

        quantidade_no_carrinho = sum(
            item["quantidade"]
            for item in carrinho
            if item["id"] == id_produto
        )

        quantidade_total = quantidade_no_carrinho + quantidade

        if quantidade_total > estoque:
            disponivel = max(0, estoque - quantidade_no_carrinho)

            print("\nEstoque insuficiente!")
            print(f"Estoque total: {estoque:.3f} kg")
            print(f"Já no carrinho: {quantidade_no_carrinho:.3f} kg")
            print(f"Disponível para adicionar: {disponivel:.3f} kg")
            return

        for item in carrinho:
            if item["id"] == id_produto:
                item["quantidade"] += quantidade
                print("Quantidade atualizada no carrinho.")
                return

        carrinho.append({
            "id": id_produto,
            "codigo": codigo,
            "nome": nome,
            "quantidade": quantidade,
            "preco": preco
        })

        print(f"{nome} adicionado ao carrinho.")

    except ValueError:
        print("Digite uma quantidade válida.")

    except sqlite3.Error as erro:
        print(f"Erro no banco de dados: {erro}")

    finally:
        if conn:
            conn.close()


def mostrar_carrinho(carrinho):
    if not carrinho:
        print("\nCarrinho vazio.")
        return

    total = 0

    print("\n========== SEU CARRINHO ==========")

    for i, item in enumerate(carrinho, start=1):
        subtotal = item["quantidade"] * item["preco"]
        total += subtotal

        print(f"\nProduto {i}")
        print(f"Código: {item['codigo']}")
        print(f"Nome: {item['nome']}")
        print(f"Preço por kg: R$ {item['preco']:.2f}")
        print(f"Quantidade: {item['quantidade']:.3f} kg")
        print(f"Subtotal: R$ {subtotal:.2f}")
        print("--------------------------------")

    print(f"TOTAL DO PEDIDO: R$ {total:.2f}")


def remover_produto(carrinho):
    if not carrinho:
        print("Carrinho vazio.")
        return

    mostrar_carrinho(carrinho)

    try:
        indice = int(input("\nNúmero do produto que deseja remover: "))

        if indice < 1 or indice > len(carrinho):
            print("Número inválido.")
            return

        removido = carrinho.pop(indice - 1)
        print(f"{removido['nome']} removido do carrinho.")

    except ValueError:
        print("Digite um número válido.")


def pagar_pedido(carrinho):
    if not carrinho:
        print("Não há produtos no carrinho.")
        return False

    conn = None

    try:
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("BEGIN IMMEDIATE")

        total = 0

        # Confere novamente os produtos e o estoque.
        for item in carrinho:
            cursor.execute("""
                SELECT nome, quantidade, preco
                FROM produtos
                WHERE id = ? AND ativo = 1
            """, (item["id"],))

            produto = cursor.fetchone()

            if produto is None:
                raise ValueError(
                    f"O produto {item['nome']} não está mais disponível."
                )

            nome, estoque, preco = produto

            if estoque < item["quantidade"]:
                raise ValueError(
                    f"Estoque insuficiente para {nome}. "
                    f"Disponível: {estoque:.3f} kg."
                )

            # Atualiza o preço para o valor atual do banco.
            item["preco"] = preco
            total += item["quantidade"] * preco

        mostrar_carrinho(carrinho)

        print(f"\nTOTAL A PAGAR: R$ {total:.2f}")

        confirmar = input(
            "\nConfirmar pagamento? (s/n): "
        ).strip().lower()

        if confirmar != "s":
            conn.rollback()
            print("Pagamento cancelado.")
            return False

        # Desconta as quantidades do estoque.
        for item in carrinho:
            cursor.execute("""
                UPDATE produtos
                SET quantidade = quantidade - ?
                WHERE id = ?
                  AND ativo = 1
                  AND quantidade >= ?
            """, (
                item["quantidade"],
                item["id"],
                item["quantidade"]
            ))

            if cursor.rowcount != 1:
                raise ValueError(
                    f"Não foi possível atualizar o estoque de {item['nome']}."
                )

        conn.commit()

        print("\n========== PAGAMENTO ==========")
        print(f"Valor total: R$ {total:.2f}")
        print("Pagamento simulado com sucesso!")
        print("Obrigado pela compra.")

        carrinho.clear()
        return True

    except (ValueError, sqlite3.Error) as erro:
        if conn:
            conn.rollback()

        print(f"\nErro ao finalizar pedido: {erro}")
        return False

    finally:
        if conn:
            conn.close()
