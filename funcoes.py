from colors import bcolors

def salvar_contato(input_nome, input_telefone, input_email, lista):
    print("\nAcionar novo contato:")

    contato = {"nome" : input_nome, "telefone" : input_telefone, "email": input_email, "favorito": False}
    lista.append(contato)
    print("O contato foi salvo com sucesso!\n")


def editar_contato(input_indice, input_nome, input_telefone, input_email, lista):
    
    indice_correto = input_indice - 1
    if 0 <= indice_correto < len(lista):
        lista[indice_correto]["nome"] = input_nome
        lista[indice_correto]["telefone"] = input_telefone
        lista[indice_correto]["email"] = input_email
        
    else:
        print("Indice de contato inválido!")

    
    print("Contato editado com sucesso\n")


def deletar_contato(input_indice, lista):
    
    indice_correto = input_indice - 1
    if 0 <= indice_correto < len(lista):   
       lista.pop(indice_correto)
    else:
        print("Indice de contato inválido!")

    print("Contato deletado com sucesso\n")

def favoritar_contato(input_indice, lista):
    
    indice_correto = input_indice - 1
    if 0 <= indice_correto < len(lista):
        lista[indice_correto]["favorito"] = not lista[indice_correto]["favorito"]
    else:
        print("Indice de contato inválido!")
    
    print("Contato favoritado!\n")

def ver_contatos(lista):
    lista.sort(key=lambda c: not c["favorito"])
    for indice, contato in enumerate(lista, start = 1):
        
        nome = contato["nome"]
        telefone = contato["telefone"]
        email = contato["email"]

        if contato["favorito"]:
            print(f"⭐ {indice}. {nome}, {telefone}, {email}")
        else:
            print(f"{indice}. {nome}, {telefone}, {email}")


def mostrar_menu():
    print("\n")
    print(bcolors.GREEN + "1 - Adicionar Contato")
    print(bcolors.GREEN + "2 - Editar Contato")
    print(bcolors.GREEN + "3 - Deletar Contato")
    print(bcolors.GREEN + "4 - Favoritar Contato")
    print(bcolors.RED + "5 - Sair")
