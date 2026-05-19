# Lista onde as tarefas vão ficar guardadas
tarefas = []


# Função que adiciona uma tarefa
def adicionar_tarefa():
    nova_tarefa = input("Digite a tarefa: ")
    tarefas.append(nova_tarefa)
    print(">> Tarefa adicionada!")


# Função que mostra todas as tarefas
def ver_tarefas():
    print("--- SUAS TAREFAS ---")
    for indice, tarefa in enumerate(tarefas, start=1):
        print(indice, "-", tarefa)


# Função que remove uma tarefa
def remover_tarefa():
    print("--- QUAL TAREFA REMOVER? ---")
    for indice, tarefa in enumerate(tarefas, start=1):
        print(indice, "-", tarefa)
    numero = input("Digite o número da tarefa: ")
    if numero.isdigit() and 1 <= int(numero) <= len(tarefas):
        removida = tarefas.pop(int(numero) - 1)
        print(">> Tarefa removida:", removida)
    else:
        print(">> Número inválido!")


# Função que mostra o menu
def mostrar_menu():
    print("=== MINHA LISTA DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")


# Função que carrega as tarefas do arquivo
def carregar_tarefas():
    try:
        with open("tarefas.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                tarefas.append(linha.strip())
    except FileNotFoundError:
        pass


# Função que salva as tarefas num arquivo
def salvar_tarefas():
    with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
        for tarefa in tarefas:
            arquivo.write(tarefa + "\n")


# Carrega as tarefas salvas antes de começar
carregar_tarefas()


# Parte principal: o laço que faz o programa rodar
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_tarefa()
    elif opcao == "2":
        ver_tarefas()
    elif opcao == "3":
        remover_tarefa()
    elif opcao == "4":
        salvar_tarefas()
        print(">> Saindo...")
        break
    else:
        print(">> Opção inválida!")