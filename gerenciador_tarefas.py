import json

ARQUIVO_BD = "tarefas.json"


# ==========================================
# RESPONSÁVEL: VINICIUS (Persistência)
# ==========================================
def carregar_dados(nome_arquivo):
    """Lê o arquivo JSON de forma blindada (baseado no código do professor)."""
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            dados = json.load(f)

            # Garante que, se for lido um dicionário solto, ele é envolvido numa lista
            if type(dados) is dict:
                dados = [dados]
            # Garante que, se for lida qualquer outra coisa estranha, inicia zerado
            elif type(dados) is not list:
                dados = []
            return dados

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def salvar_dados(nome_arquivo, lista_dados):
    """Persiste a lista atualizada no disco com json.dump()."""
    # TODO (Integrante 1): Vinicius - Implementar a escrita no arquivo JSON
    # Dica: usar with open(nome_arquivo, 'w', encoding='utf-8') as f:
    # e json.dump(lista_dados, f, ensure_ascii=False, indent=4)
    pass


# ==========================================
# RESPONSÁVEL: STEFANO (Cadastro e ID)
# ==========================================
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
    print("\n--- NOVA TAREFA ---")

    titulo = input("Título da tarefa: ").strip()
    if not titulo:
        print("[ERRO] O título não pode ficar vazio.")
        return False

    try:
        prioridade = int(input("Prioridade (1 a 5): "))
        if prioridade < 1 or prioridade > 5:
            print("[ERRO] A prioridade deve estar entre 1 e 5.")
            return False
    except ValueError:
        print("[ERRO] Digite um número inteiro válido para a prioridade.")
        return False

    prazo = input("Prazo (ex: 30/11/2026): ").strip()
    status = input("Status (ex: pendente, em andamento, concluída): ").strip()
    if not status:
        status = "pendente"  # valor padrão

    novo_id = gerar_novo_id(lista_dados)

    nova_tarefa = {
        "id": novo_id,
        "titulo": titulo,
        "prioridade": prioridade,
        "prazo": prazo,
        "status": status,
    }

    lista_dados.append(nova_tarefa)
    print(f"[SUCESSO] Tarefa #{novo_id} '{titulo}' cadastrada!")
    return True


# ==========================================
# RESPONSÁVEL: KARINE (Listagem e Busca)
# ==========================================
def listar_tarefas(lista_dados):
    """Exibe os registros formatados no terminal."""
    print("\n--- LISTA DE TAREFAS ---\n")
    if len(lista_dados) == 0:
        print("Nenhuma tarefa cadastrada.")
    else:
        for i in lista_dados:
            print(f"ID: {i['id']:03d} | Status: [{i['status']}] {i['titulo']} | Prioridade: {i['prioridade']} | Prazo: {i['prazo']}")
            print()


def buscar_tarefa(lista_dados):
    """Permite pesquisar tarefas por título, prioridade ou status."""
    print("\n--- BUSCAR TAREFA ---\n")
    # TODO (Integrante 3): Karine
    # 1. Verificar se lista_dados está vazia
    # 2. Perguntar o critério de busca (ex: 1-Título, 2-Prioridade, 3-Status)
    # 3. Percorrer lista_dados e exibir apenas as tarefas que batem com o filtro
    # 4. Se nenhuma tarefa for encontrada, avisar o usuário
    print("[EM CONSTRUÇÃO] Função buscar_tarefa")


# ==========================================
# RESPONSÁVEL: GUILHERME (Edição, Remoção e Menu)
# ==========================================
def editar_tarefa(lista_dados):
    """Localiza uma tarefa pelo ID e permite atualizar seus campos."""
    print("\n--- EDIÇÃO DE TAREFA ---\n")
    # TODO (Você): Guilherme
    # 1. Pedir id_atualizar (validar int com try/except ValueError)
    # 2. Procurar na lista_dados (igual no código do professor)
    # 3. Se achar: mostrar dados atuais, pedir novos (titulo, prioridade, prazo, status), atualizar e retornar True
    # 4. Se não achar: avisar erro e retornar False

    try:
        # Buscar ID + mostrar o registro...
        id_atualizar = int(input("Digite o ID da tarefa a ser atualizada/editada: "))
        tarefa_encontrada = False

    except ValueError:
        print("[Erro]: O ID da tarefa deve ser um número inteiro positivo.")

    for tarefa in lista_dados:
        if tarefa["id"] == id_atualizar:
            # Imprime a tarefa avisando da edição...
            print(f"\nEditando tarefa de ID: ( {tarefa['id']:03d} ) Status: [{tarefa['status']}] | Título: {tarefa['titulo']} | Prioridade: {tarefa['prioridade']} | Prazo: {tarefa['prazo']} |")
            print()

            # Solicita novos dados para a tarefa (status, título, prioridade e prazo)
            status_atualizado = str(input("Informe o status da tarefa: "))
            titulo_atualizado = str(input("Novo Título: "))
            prioridade_atualizado = int(input("Nova Prioridade: "))
            prazo_atualizado = str(input("Informe o prazo de entrega da tarefa: "))

            # Atualiza a tarefa na tarefa local...
            tarefa['status'] = status_atualizado
            tarefa['titulo'] = titulo_atualizado
            tarefa['prioridade'] = prioridade_atualizado
            tarefa['prazo'] = prazo_atualizado

            # TODO: Faltou fazer a parte de salvar a atualização aqui.

            tarefa_encontrada = True
            break

    return False


def remover_tarefa(lista_dados):
    """Localiza uma tarefa pelo ID e a remove da lista."""
    print("\n--- EXCLUSÃO DE TAREFA ---\n")
    # TODO (Você): Guilherme
    # 1. Pedir id_remover (validar int com try/except ValueError)
    # 2. Procurar na lista_dados e dar lista_dados.remove(tarefa)
    # 3. Retornar True se removeu, ou False se não encontrou
    print("[EM CONSTRUÇÃO] Função remover_tarefa")
    return False


# ==========================================
# PROGRAMA PRINCIPAL (Controlador do Menu)
# ==========================================
def main():
    tarefas = carregar_dados(ARQUIVO_BD)

    while True:
        print("\n" + "=" * 35)
        print("   GERENCIADOR DE TAREFAS (TO-DO)")
        print("=" * 35)
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Editar Tarefa")
        print("4. Remover Tarefa")
        print("5. Buscar Tarefa")
        print("6. Sair")
        print("=" * 35)

        try:
            opcao = int(input("\nEscolha (1-6): "))

            match opcao:
                case 1:
                    if cadastrar_tarefa(tarefas):
                        salvar_dados(ARQUIVO_BD, tarefas)

                case 2:
                    listar_tarefas(tarefas)

                case 3:
                    if editar_tarefa(tarefas):
                        salvar_dados(ARQUIVO_BD, tarefas)

                case 4:
                    if remover_tarefa(tarefas):
                        salvar_dados(ARQUIVO_BD, tarefas)

                case 5:
                    buscar_tarefa(tarefas)

                case 6:
                    print("Salvando dados e encerrando o sistema. Até logo!")
                    break

                case _:
                    print("[AVISO] Opção inválida. Escolha entre 1 e 6.")

        except ValueError:
            print("[ERRO DE ENTRADA] Formato inválido! Digite apenas números.")


if __name__ == "__main__":
    main()