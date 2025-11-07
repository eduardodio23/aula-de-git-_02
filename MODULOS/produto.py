produto = {}

def cadastrarProduto():
    codigo = input("Código do produto: ")
    sessao = input("Sessão do produto: ")
    nome = input("Nome: ")
    preco = float(input("Preço: "))
    validade = input("Validade: ")
    quantidade = int(input("Quantidade em estoque: "))
    produto[codigo] = {"sessao": sessao, "nome": nome, "preco": preco, "quantidade": quantidade , "validade": validade}
    print("Produto cadastrado com sucesso.\n")


def ProcurarProdutos():
    if not produto:
        print("Nenhum produto cadastrado.\n")
        return

    codigo = input("Digite o código do produto que você deseja olhar: ")
    if codigo not in produto:
        print("Produto não encontrado.\n")
        return

    dados = produto[codigo]
    print(f"Código: {codigo} | Sessão: {dados['sessao']} | Nome: {dados['nome']} | Preço: R${dados['preco']:.2f} | Estoque: {dados['quantidade']} | Validade: {dados['validade']}")
    confirmacao = input("Deseja excluir o produto? (s/n): ").lower()
    if confirmacao == 's':
        del produto[codigo]
        print("Produto excluído com sucesso.\n")
    else:
        print("Exclusão cancelada.\n")


def listarProdutos():
    if not produto:
        print("Nenhum produto cadastrado.\n")
        return

    print("Produtos cadastrados:\n")
    for codigo, dados in produto.items():
        print(f"Código: {codigo} | Sessão: {dados['sessao']} | Nome: {dados['nome']} | Preço: R${dados['preco']:.2f} | Estoque: {dados['quantidade']} | Validade: {dados['validade']}")
        if dados['quantidade'] < 5:
            print("Estoque baixo!")
    print()


def alterarProduto():
    if not produto:
        print("Nenhum produto cadastrado.\n")
        return

    codigo = input("Informe o código do produto para alterar: ")
    if codigo not in produto:
        print("Produto não cadastrado.\n") 
        return

    alterar = input("O que você deseja alterar? (nome/preço/quantidade/validade): ").lower()
    if alterar == "nome":
        produto[codigo]['nome'] = input("Novo nome: ")
    elif alterar == "preço":
        produto[codigo]['preco'] = float(input("Novo preço: "))
    elif alterar == "quantidade":
        produto[codigo]['quantidade'] = int(input("Nova quantidade: "))
    elif alterar == "validade":
        produto[codigo]['validade'] = input("Nova validade: ")
    else:
        print("Opção inválida.\n")
        return

    print("Produto alterado com sucesso.\n")


def venderProduto():
    if not produto:
        print("Nenhum produto cadastrado.\n")
        return

    nome_produto = input("Nome do produto: ").lower()
    for codigo, dados in produto.items():
        if dados['nome'].lower() == nome_produto:
            quantidade = int(input("Quantidade a vender: "))
            if dados['quantidade'] >= quantidade:
                dados['quantidade'] -= quantidade
                total = dados['preco'] * quantidade
                print(f"Venda realizada! Total: R${total:.2f}\n")
            else:
                print("Estoque insuficiente.\n")
            break
    else:
        print("Produto não encontrado.\n")


def excluirProduto():
    if not produto:
        print("Nenhum produto cadastrado.\n")
        return

    nome_produto = input("Nome do produto: ").lower()
    for codigo, dados in produto.items():
        if dados['nome'].lower() == nome_produto:
            confirmacao = input(f"Tem certeza que deseja excluir o produto '{dados['nome']}'? (s/n): ").lower()
            if confirmacao == 's':
                del produto[codigo]
                print("Produto excluído com sucesso.\n")
            else:
                print("Exclusão cancelada.\n")
            break
    else:
        print("Produto não encontrado.\n")
