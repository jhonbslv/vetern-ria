from classes import *

listaanimais = []

def cadastrar_animal():
    print("\ncadastro de animais")
    print("1 - cachorro")
    print("2 - gato")
    print("3 - leão")
    tipo = input("escolha o tipo: ")

    nome = input("nome: ")
    peso = float(input("peso (kg): "))
    raca = input("raça: ")
    cor = input("cor: ")

    if tipo == "1":
        listaanimais.append(Cachorro(nome, peso, raca, cor))
    elif tipo == "2":
        listaanimais.append(Gato(nome, peso, raca, cor))
    elif tipo == "3":
        listaanimais.append(Leao(nome, peso, raca, cor))
    else:
        print("tipo errado!")


def listar_animais():
    print("\nlista de animais cadastrado")
    if not listaanimais:
        print("nenhum animal cadastrado.")
        return
    
    for i, animal in enumerate(listaanimais):
        print(f"{i+1}. {animal.__class__.__name__} - nome: {animal.getNome()}, peso: {animal.getPeso()}kg, raça: {animal.getRaca()}, cor: {animal.getCor()}")


def atualizar_animal():
    listar_animais()
    if not listaanimais:
        return
    
    nome = input("\ndigite o nome do animal que deseja atualizar: ")
    
    for animal in listaanimais:
        if animal.getNome().lower() == nome.lower():
            print("o que deseja atualizar?")
            print("1 - nome")
            print("2 - peso")
            print("3 - raça")
            print("4 - cor")
            opcao = input("escolha: ")

            if opcao == "1":
                novo_nome = input("novo nome: ")
                animal.setNome(novo_nome)
            elif opcao == "2":
                novo_peso = float(input("novo peso (kg): "))
                animal.setPeso(novo_peso)
            elif opcao == "3":
                nova_raca = input("nova raça: ")
                animal.setRaca(nova_raca)
            elif opcao == "4":
                nova_cor = input("nova cor: ")
                animal.setCor(nova_cor)
            else:
                print("opção errado!")
            print("cadastro atualizado com sucesso!")
            return
    
    print("animal não encontrado")