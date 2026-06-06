import pickle

# SALVAR E CARREGAR DADOS ==============================================================


def salvar_dados(servicos):
    with open("servicos.pkl", "wb") as arquivo:
        pickle.dump(servicos, arquivo)


def carregar_dados():
    try:
        with open("servicos.pkl", "rb") as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return {
            "Formatação Básica": 140,
            "Remoção de Vírus": 120,
            "Limpeza Interna Desktop": 120,
            "Instalação do Windows": 130,
            "Diagnóstico Técnico": 80
        }

# FUNÇÕES =============================================================================

Itens = carregar_dados()

def mostrar_itens(servicos):
    print("\n=== SERVIÇOS CADASTRADOS ===")

    if not servicos:
        print("Nenhum serviço cadastrado.")
        return

    for servico in sorted(servicos.keys(), key=str.lower):
     print(f"{servico}: R${servicos[servico]:.2f}")


def adicionar_servico(servicos):
    nome = input("Nome do serviço desejado: ".strip().upper())
    
    if nome in servicos:
        print("Esse serviço já existe!".upper())
        return

    while True:
        try:
            preco = float(input("Preço: R$ "))
            break
        except ValueError:
            print("Digite um valor numérico válido.")

    servicos[nome] = preco
    salvar_dados(servicos)

    print("Serviço adicionado com sucesso!")


def editar_servico(servicos):
    nome_atual = input("Digite o nome do serviço que deseja editar: ")

    if nome_atual in servicos:
        novo_nome = input("Novo nome do serviço: ")

        while True:
            try:
                novo_preco = float(input("Novo preço: R$ "))
                break
            except ValueError:
                print("Digite um valor numérico válido.")

        del servicos[nome_atual]
        servicos[novo_nome] = novo_preco

        salvar_dados(servicos)
        print("Serviço atualizado com sucesso!")

    else:
        print("Serviço não encontrado.")


def remover_servico(servicos):
    nome = input("Digite o nome do serviço que deseja remover: ")

    if nome in servicos:
        del servicos[nome]
        salvar_dados(servicos)
        print("Serviço removido com sucesso!")
    else:
        print("Serviço não encontrado.")



# PRINCIPAL =========================================================================

Itens = carregar_dados()


while True:
    print("\n============== LOJA DE INFORMÁTICA ================")
    print("1. Adicionar Serviço")
    print("2. Editar Serviço")
    print("3. Lista de Serviços")
    print("4. Remover Serviço")
    print("5. Sair do Sistema")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        adicionar_servico(Itens)

    elif opcao == "2":
        editar_servico(Itens)

    elif opcao == "3":
        mostrar_itens(Itens)

    elif opcao == "4":
        remover_servico(Itens)

    elif opcao == "5":
        salvar_dados(Itens)
        print("Dados salvos com sucesso!")
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida! Tente novamente.")

# =========================================================================================1