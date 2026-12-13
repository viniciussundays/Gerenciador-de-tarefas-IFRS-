from src.listagem import exibir_tarefa
from src.validacoes import selecionar_status

def buscar_tarefa(lista_dados):
    """Permite pesquisar tarefas por título, prioridade ou status."""
    print("\n--- BUSCAR TAREFA ---\n")

    # 1. Verifica se a lista está vazia
    if len(lista_dados) == 0:
        print("Nenhuma tarefa cadastrada.")
        return

    # 2. Perguntar o critério de busca em loop até receber opção válida
    while True:
        try:
            opcao = int(input(
                "1 - Buscar por título\n"
                "2 - Buscar por prioridade\n"
                "3 - Buscar por status\n"
                "0 - Voltar ao menu\n"
                "Escolha uma opção: "
            ))
            if opcao in (0, 1, 2, 3):
                break
            print("[AVISO] Opção inválida! Escolha entre 0 e 3.\n")
        except ValueError:
            print("[ERRO] Digite apenas números inteiros (0 a 3).\n")

    match opcao:
        case 0:
            return

        # BUSCA POR TÍTULO
        case 1:
            print("Buscando por título...\n")
            continuar = True

            while continuar:
                aqui = input("Digite o título que procura: ").strip().lower()

                if not aqui:
                    print("Digite um título válido!")
                    continue

                encontrou = False

                for tarefa in lista_dados:
                    if aqui in tarefa["titulo"].lower():
                        if not encontrou:
                            print("Título encontrado:\n")
                        exibir_tarefa(tarefa)
                        encontrou = True

                if encontrou:
                    continuar = False

                if not encontrou:
                    print("Título não encontrado!")

                    opcao_busca = 0

                    while opcao_busca not in (1, 2):
                        try:
                            opcao_busca = int(input(
                                "1 - Tentar novamente\n"
                                "2 - Voltar ao menu\n"
                                "Escolha uma opção: "
                            ))
                        except ValueError:
                            opcao_busca = 0

                        if opcao_busca not in (1, 2):
                            print("Opção inválida.")

                    match opcao_busca:
                        case 1:
                            continuar = True
                        case 2:
                            continuar = False

        # BUSCA POR PRIORIDADE
        case 2:
            print("Buscando por prioridade...\n")
            continuar = True

            while continuar:
                try:
                    prioridade_busca = int(input(
                        "Digite o número da prioridade: "
                    ))
                except ValueError:
                    print("Digite apenas números!")
                    continue

                encontrou = False

                for tarefa in lista_dados:
                    if prioridade_busca == tarefa["prioridade"]:
                        if not encontrou:
                            print("Tarefa encontrada:\n")
                        exibir_tarefa(tarefa)
                        encontrou = True

                if encontrou:
                    continuar = False

                if not encontrou:
                    print("Prioridade não encontrada!")

                    opcao_busca = 0

                    while opcao_busca not in (1, 2):
                        try:
                            opcao_busca = int(input(
                                "1 - Tentar novamente\n"
                                "2 - Voltar ao menu\n"
                                "Escolha uma opção: "
                            ))
                        except ValueError:
                            opcao_busca = 0

                        if opcao_busca not in (1, 2):
                            print("Opção inválida.")

                    match opcao_busca:
                        case 1:
                            continuar = True
                        case 2:
                            continuar = False

        # BUSCA POR STATUS
        case 3:
            print("Buscando por status...\n")
            continuar = True

            while continuar:
                status_busca = selecionar_status().lower()

                encontrou = False

                for tarefa in lista_dados:
                    if status_busca == tarefa["status"].lower():
                        if not encontrou:
                            print("Tarefa encontrada:\n")
                        exibir_tarefa(tarefa)
                        encontrou = True

                if encontrou:
                    continuar = False

                if not encontrou:
                    print("Status não encontrado!")

                    opcao_busca = 0

                    while opcao_busca not in (1, 2):
                        try:
                            opcao_busca = int(input(
                                "1 - Tentar novamente\n"
                                "2 - Voltar ao menu\n"
                                "Escolha uma opção: "
                            ))
                        except ValueError:
                            opcao_busca = 0

                        if opcao_busca not in (1, 2):
                            print("Opção inválida.")

                    match opcao_busca:
                        case 1:
                            continuar = True
                        case 2:
                            continuar = False
