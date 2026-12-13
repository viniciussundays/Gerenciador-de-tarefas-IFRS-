def exibir_tarefa(tarefa):
    """Imprime uma única tarefa no formato padrão (usada na listagem e na busca)."""
    print(f"ID: {tarefa['id']:03d} | Status: [{tarefa['status']}] {tarefa['titulo']} | Prioridade: {tarefa['prioridade']} | Prazo: {tarefa['prazo']}")


def listar_tarefas(lista_dados):
    """Exibe os registros formatados no terminal."""
    print("\n--- LISTA DE TAREFAS ---\n")
    if len(lista_dados) == 0:
        print("Nenhuma tarefa cadastrada.")
    else:
        for i in lista_dados:
            exibir_tarefa(i)
            print()
