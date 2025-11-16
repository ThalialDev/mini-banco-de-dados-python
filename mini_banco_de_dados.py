banco = [] # matriz de registros

def mostrar_menu():
    print("\n === MINI BANCO DE DADOS ===")
    print("1 - Cadastrar pessoa")
    print("2 - Listar todas as pessoas")
    print("3 - Buscar por cidade")
    print("4 - Buscar por idade mínima")
    print("5- Sair")


while True:
    mostrar_menu()
    opcao = input("Escolha uma opção:")

    # cadastrar
    if opcao == "1":
        nome = input("Nome: ")
        idade = int(input("Idade:"))
        cidade = input("Cidade:")
        sexo = input("Sexo (M/F): ").upper()

        pessoa = [nome, idade, cidade, sexo]
        banco.append(pessoa)

        print("Pessoa cadastrada com sucesso!")

    # listar todas
    elif opcao == "2":
        if len(banco) == 0:
            print("Não há pessoas cadastradas ainda.")
        else:
            print("\n---LISTA DE PESSOAS---")
            for i in range(len(banco)):
                pessoa = banco[i]
                print(f"{i+1}. Nome: {pessoa[0]} | Idade: {pessoa[1]} | Cidade: {pessoa[2]} | Sexo: {pessoa[3]}")
        
    # buscar por cidade
    elif opcao == "3":
        cidade_busca = input("Digite a cidade para buscar:")
        encontrou = False

        print(f"\n---Pessoas da cidade: {cidade_busca}---")
        for i in range(len(banco)):
            pessoa = banco[i]
            if pessoa[2].lower() == cidade_busca.lower():
                print(f"Nome: {pessoa[0]} | Idade: {pessoa[1]} | Sexo: {pessoa[3]}")
                encontrou = True
            if not encontrou:
                print("Nenhuma pessoa encontrada nessa cidade.")
    # buscar por idade mínima
    elif opcao == "4":
        idade_min = int(input("Mostrar pessoas com idade a partir de : "))
        encontrou = False

        print(f"\n---Pessoas com idade >= {idade_min}---")
        for i in range(len(banco)):
            pessoa = banco[i]
            if pessoa[1] >= idade_min:
                print(f"Nome: {pessoa[0]} | Idade: {pessoa[1]} | Cidade: {pessoa[2]} | Sexo {pessoa[3]}")
                encontrou = True
            if not encontrou:
                print("Ninguém encontrado com essa idade ou mais.")
    
    #sair
    elif opcao == "5":
        print("Encerrando o sistema...")
        break
    else:
        print("Opção inválida, tente novamente.")
