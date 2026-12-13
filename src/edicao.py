from src.validacoes import validar_data, selecionar_status

def editar_tarefa(lista_dados):
    """Localiza uma tarefa pelo ID e permite atualizar seus campos."""
    print("\n--- EDIÇÃO DE TAREFA ---\n")

    if len(lista_dados) == 0:
        print("Nenhuma tarefa cadastrada para editar.")
        return False

    try:
        id_atualizar = int(input("Digite o ID da tarefa a ser atualizada/editada: "))
    except ValueError:
        print("[ERRO] O ID da tarefa deve ser um número inteiro.")
        return False

    for tarefa in lista_dados:
        if tarefa["id"] == id_atualizar:
            print(f"\nEditando tarefa de ID: ({tarefa['id']:03d}) | Status: [{tarefa['status']}] | Título: {tarefa['titulo']} | Prioridade: {tarefa['prioridade']} | Prazo: {tarefa['prazo']}\n")

            print("Pressione Enter para manter o valor atual de cada campo.")

            titulo_atualizado = input(f"Novo título [{tarefa['titulo']}]: ").strip()
            if not titulo_atualizado:
                titulo_atualizado = tarefa['titulo']

            # Loop dedicado apenas à prioridade para não perder os campos já digitados
            while True:
                entrada_prioridade = input(f"Nova prioridade (1 a 5) [{tarefa['prioridade']}]: ").strip()
                if not entrada_prioridade:
                    prioridade_atualizada = tarefa['prioridade']
                    break
                try:
                    prioridade_atualizada = int(entrada_prioridade)
                    if 1 <= prioridade_atualizada <= 5:
                        break
                    print("[ERRO] A prioridade deve estar entre 1 e 5. Tente novamente.")
                except ValueError:
                    print("[ERRO] A prioridade deve ser um número inteiro de 1 a 5. Tente novamente.")

            while True:
                prazo_atualizado = input(f"Novo prazo de entrega [{tarefa['prazo']}]: ").strip()
                if not prazo_atualizado:
                    prazo_atualizado = tarefa['prazo']
                    break
                if validar_data(prazo_atualizado):
                    break
                print("[ERRO] Informe uma data válida no formato dd/mm/aaaa. Tente novamente.")

            status_atualizado = selecionar_status(tarefa['status'])

            tarefa['status'] = status_atualizado
            tarefa['titulo'] = titulo_atualizado
            tarefa['prioridade'] = prioridade_atualizada
            tarefa['prazo'] = prazo_atualizado

            print(f"\n[SUCESSO] Tarefa ID {id_atualizar:03d} atualizada!")
            return True

    print(f"\n[ERRO] Tarefa com ID {id_atualizar} não encontrada.")
    return False
