from estoque import criar_tabela,cadastrar_produto, listar_produtos, atualizar_produto, remover_produto

def menu():
    criar_tabela()

    while True:
        print("=== Bem vindo a Salamelândia! ===")
        print("1. Iniciar Caixa")
        print("2. Estoque")
       
        opcao = input("Escolha uma opção: ").strip()

        if opcao == 1:
            print("=== Bem vindo a Salamelândia! ===")
            print("Digite o código de um produto para iniciar o pedido")
        elif opcao == 2:
            print("=== Gerenciamento de Estoque ===")
            print("=== Bem vindo a Salâmelandia! ===")
            print("1. Cadastrar produto")
            print("2. Listar produtos")
            print("3. Atualizar produto")
            print("4. Remover produto")
            print("5. Sair")
            opcao2 = input("Escolha uma opção: ").strip()
            if opcao2 == "1":
                cadastrar_produto()
            elif opcao2 == "2":
                listar_produtos()
            elif opcao2 == "3":
                atualizar_produto()
            elif opcao2 == "4":
                remover_produto()
            elif opcao2 == "5":
                print("Ué. pode isso?")
                break
            else:
                print("Opção inválida. Tente novamente.\n")


if __name__ == "__main__":
    menu()
