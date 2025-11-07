import produto


SENHA_CORRETA = "1234"

tentativas = 3
while tentativas > 0:
    senha = input("Digite a senha de acesso: ")
    if senha == SENHA_CORRETA:
        print("\nAcesso permitido.\n")
        break
    else:
        tentativas -= 1
        print(f"Senha incorreta. Tentativas restantes: {tentativas}")

if tentativas == 0:
    print("Número máximo de tentativas excedido. Encerrando o programa.")
    exit()  

while True:
    print("-------- Menu Funcionário ----------")
    print("1 - Cadastrar Produto")
    print("2 - Listar Produtos")
    print("3 - Pesquisar Produto")
    print("4 - Alterar Produto")
    print("5 - Vender Produto")
    print("6 - Excluir Produto")
    print("0 - Sair")
    print("------------------------------------")

    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        produto.cadastrarProduto()
    elif opcao == '2':
        produto.listarProdutos()
    elif opcao == '3':
        produto.ProcurarProdutos()
    elif opcao == '4':
        produto.alterarProduto()
    elif opcao == '5':
        produto.venderProduto()
    elif opcao == '6':
        produto.excluirProduto()
    elif opcao == '0':
        print("Saindo...")
        break
    else:
        print("Opção inválida. Tente novamente.\n")

