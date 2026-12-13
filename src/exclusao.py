from src.listagem import exibir_tarefa

def remover_tarefa(lista_dados):
    """Localiza uma tarefa pelo ID e a remove da lista."""
    print("\n--- EXCLUSÃO DE TAREFA ---\n")

    if len(lista_dados) == 0:
        print("Nenhuma tarefa cadastrada para remover.")
        return False

    try:
        id_remover = int(input("Digite o ID da tarefa a ser removida: "))
        tarefa_encontrada = False

        for tarefa in lista_dados:
            if tarefa["id"] == id_remover:
                exibir_tarefa(tarefa)
                while True:
                    confirmacao = input("Tem certeza? (s/n): ").strip().lower()
                    if confirmacao == "s":
                        break
                    if confirmacao == "n":
                        print("[AVISO] Exclusão cancelada.")
                        return False
                    print("[ERRO] Digite s para confirmar ou n para cancelar.")

                lista_dados.remove(tarefa)
                tarefa_encontrada = True
                break

        if tarefa_encontrada:
            print(f"\n[SUCESSO] Tarefa ID {id_remover:03d} removida definitivamente!")
            return True
        else:
            print(f"\n[ERRO] Tarefa com ID {id_remover} não encontrada.")
            return False

    except ValueError:
        print("[ERRO] O ID da tarefa deve ser um número inteiro.")
        return False
