from pathlib import Path
from src.persistencia import carregar_dados, salvar_dados
from src.cadastro import cadastrar_tarefa
from src.listagem import listar_tarefas
from src.busca import buscar_tarefa
from src.edicao import editar_tarefa
from src.exclusao import remover_tarefa

RAIZ = Path(__file__).resolve().parents[1]
ARQUIVO_BD = RAIZ / "data" / "tarefas.json"
LEGADO = RAIZ / "tarefas.json"

def main(arquivo_bd=None):
    """Executa o menu, permitindo injetar um arquivo de dados em testes."""
    if arquivo_bd is None:
        arquivo_bd = ARQUIVO_BD if not LEGADO.exists() else LEGADO
    tarefas = carregar_dados(arquivo_bd)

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
                        salvar_dados(arquivo_bd, tarefas)

                case 2:
                    listar_tarefas(tarefas)

                case 3:
                    if editar_tarefa(tarefas):
                        salvar_dados(arquivo_bd, tarefas)

                case 4:
                    if remover_tarefa(tarefas):
                        salvar_dados(arquivo_bd, tarefas)

                case 5:
                    buscar_tarefa(tarefas)

                case 6:
                    print("Encerrando o sistema. Até logo!")
                    break

                case _:
                    print("[AVISO] Opção inválida. Escolha entre 1 e 6.")

        except ValueError:
            print("[ERRO DE ENTRADA] Formato inválido! Digite apenas números.")
