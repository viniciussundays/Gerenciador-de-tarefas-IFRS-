from src.validacoes import validar_data, selecionar_status

def gerar_novo_id(lista_dados):
    """Calcula o próximo ID seguro evitando duplicação após exclusões."""
    if len(lista_dados) == 0:
        return 1

    maior_id = 0
    for tarefa in lista_dados:
        if tarefa["id"] > maior_id:
            maior_id = tarefa["id"]
    return maior_id + 1


def cadastrar_tarefa(lista_dados):
    """Coleta dados da tarefa, cria o dicionário e adiciona à lista."""
    print("\n--- NOVA TAREFA ---\n")
    try:
        titulo = input("Título da tarefa: ").strip()
        if not titulo:
            print("[ERRO] O título não pode ficar em branco.")
            return False

        while True:
            try:
                prioridade = int(input("Prioridade (1 a 5): "))
                if 1 <= prioridade <= 5:
                    break
                print("[ERRO] A prioridade deve estar entre 1 e 5. Tente novamente.")
            except ValueError:
                print("[ERRO] A prioridade deve ser um número inteiro de 1 a 5. Tente novamente.")

        while True:
            prazo = input("Prazo de entrega (ex: 05/12/2026): ").strip()
            if validar_data(prazo):
                break
            print("[ERRO] Informe uma data válida no formato dd/mm/aaaa. Tente novamente.")

        status = selecionar_status()

        novo_id = gerar_novo_id(lista_dados)

        nova_tarefa = {
            "id": novo_id,
            "titulo": titulo,
            "prioridade": prioridade,
            "prazo": prazo,
            "status": status
        }

        lista_dados.append(nova_tarefa)
        print(f"\n[SUCESSO] Tarefa '{titulo}' (ID: {novo_id:03d}) cadastrada!")
        return True

    except ValueError:
        print("[ERRO] A prioridade deve ser um número inteiro de 1 a 5.")
        return False
