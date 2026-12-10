
from estoque import (
    criar_tabela,
    cadastrar_produto,
    listar_produtos,
    atualizar_produto,
    remover_produto
)

from vendas import iniciar_pedido


def menu_estoque():
    while True:
        print("\n========== GERENCIAMENTO DE ESTOQUE ==========")
        print("1. Cadastrar produto")
        print("2. Listar produtos")
        print("3. Atualizar produto")
        print("4. Remover produto")
        print("5. Voltar ao menu principal")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_produto()

        elif opcao == "2":
            listar_produtos()

        elif opcao == "3":
            atualizar_produto()

        elif opcao == "4":
            remover_produto()

        elif opcao == "5":
            break

        else:
            print("Opção inválida. Tente novamente.")


def menu():
    criar_tabela()

    while True:
        print("\n========== SALAMELÂNDIA ==========")
        print("1. Iniciar Caixa")
        print("2. Gerenciar Estoque")
        print("3. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            iniciar_pedido()

        elif opcao == "2":
            menu_estoque()

        elif opcao == "3":
            print("OXi pode isso?")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
