from colors import bcolors 
from funcoes import salvar_contato, editar_contato, deletar_contato, favoritar_contato, ver_contatos, mostrar_menu

lista_de_contatos = []

while True:
    print(bcolors.WHITE + "Lista de Contatos:")
    ver_contatos(lista_de_contatos)

    mostrar_menu()
    escolha_usuario = int(input(bcolors.CIAN + "\nSua escolha: " + bcolors.WHITE))

    if escolha_usuario == 1:  

        nome = input("Nome:")
        telefone = input("Telefone:")
        email = input("Email:")

        salvar_contato(nome, telefone, email, lista_de_contatos)

    elif escolha_usuario == 2:
        indice = int(input("Digite o Indice para alterar o contato:"))
        nome = input("Nome:")
        telefone = input("Telefone:")
        email = input("Email:")
        
        editar_contato(indice, nome, telefone, email, lista_de_contatos)

    elif escolha_usuario == 3:
        indice = int(input("Digite o indice para deletar o contato:"))
        
        deletar_contato(indice, lista_de_contatos)

    elif escolha_usuario == 4:
        indice = int(input("Digite o indice para favoritar o contato:"))
        favoritar_contato(indice, lista_de_contatos)

    else:
        break

print(bcolors.WHITE + "Programa finalizado")