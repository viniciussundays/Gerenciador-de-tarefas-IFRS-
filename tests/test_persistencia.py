import json
import pytest
from src.persistencia import carregar_dados, salvar_dados


def test_ct001_arquivo_inexistente(arquivo):
    assert not arquivo.exists()
    dados = carregar_dados(arquivo)
    assert dados == []


def test_ct002_json_valido(arquivo, tarefas):
    arquivo.write_text(json.dumps(tarefas), encoding='utf-8')
    assert carregar_dados(arquivo) == tarefas


@pytest.mark.parametrize('conteudo', ['{', '', '[1,', 'texto'])
def test_ct003_json_corrompido(arquivo, conteudo):
    arquivo.write_text(conteudo, encoding='utf-8')
    assert carregar_dados(arquivo) == []


def test_ct004_dicionario(arquivo, tarefas):
    arquivo.write_text(json.dumps(tarefas[0]), encoding='utf-8')
    assert carregar_dados(arquivo) == [tarefas[0]]


@pytest.mark.parametrize('valor', [5, 'texto', None, True])
def test_ct005_tipo_invalido(arquivo, valor):
    arquivo.write_text(json.dumps(valor), encoding='utf-8')
    assert carregar_dados(arquivo) == []


def test_ct006_salvar(arquivo, tarefas):
    salvar_dados(arquivo, tarefas)
    assert json.loads(arquivo.read_text(encoding='utf-8')) == tarefas


def test_ct007_lista_vazia(arquivo):
    salvar_dados(arquivo, [])
    assert json.loads(arquivo.read_text(encoding='utf-8')) == []


def test_ct008_acentuacao(arquivo, tarefas):
    tarefas[0]['titulo'] = 'Revisão e conclusão'
    salvar_dados(arquivo, tarefas)
    assert 'Revisão e conclusão' in arquivo.read_text(encoding='utf-8')
    assert carregar_dados(arquivo) == tarefas


def test_ct009_sobrescrita(arquivo, tarefas):
    salvar_dados(arquivo, tarefas)
    salvar_dados(arquivo, tarefas[:1])
    assert carregar_dados(arquivo) == tarefas[:1]
