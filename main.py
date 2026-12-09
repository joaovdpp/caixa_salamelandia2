from estoque import criar_tabela,cadastrar_produto, listar_produtos, atualizar_produto, remover_produto
def menu():
    criar_tabela()

    while True:
        print("=== SISTEMA DE ESTOQUE ===")
        print("1. Cadastrar produto")
        print("2. Listar produtos")
        print("3. Atualizar produto")
        print("4. Remover produto")
        print("5. Sair")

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
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.\n")


if __name__ == "__main__":
    menu()
