import json

def carregar_dados(nome_arquivo):
    """Lê o arquivo JSON de forma blindada"""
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
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        json.dump(lista_dados, f, ensure_ascii=False, indent=4)
