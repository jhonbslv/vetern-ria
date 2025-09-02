from funcoes import *

def menu():
    while True:
        print("\nmenu clicina")
        print("1 - cadastrar animal")
        print("2 - listar animais")
        print("3 - atualizar cadastro")
        print("0 - sair")

        opcao = input("escolha: ")

        if opcao == "1":
            cadastrar_animal()
        elif opcao == "2":
            listar_animais()
        elif opcao == "3":
            atualizar_animal()
        elif opcao == "0":
            print("encerrando o aplicativo até logo!")
            break
        else:
            print("opção inválida! tente novamente.")

menu()