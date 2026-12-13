from datetime import datetime

def validar_data(data):
    """Valida se a data existe e está no formato dd/mm/aaaa."""
    if len(data) != 10 or data[2] != "/" or data[5] != "/":
        return False
    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def selecionar_status(status_atual=None):
    """Exibe os status permitidos e retorna a opção selecionada."""
    while True:
        print("\n1 - Pendente")
        print("2 - Em andamento")
        print("3 - Concluída")

        if status_atual is not None:
            print(f"Enter - Manter status atual ({status_atual})")

        opcao = input("Escolha o status: ").strip()

        if not opcao and status_atual is not None:
            return status_atual

        match opcao:
            case "1":
                return "Pendente"
            case "2":
                return "Em andamento"
            case "3":
                return "Concluída"
            case _:
                print("[ERRO] Status inválido. Escolha uma opção de 1 a 3.")
