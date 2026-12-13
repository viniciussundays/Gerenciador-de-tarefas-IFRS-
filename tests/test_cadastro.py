import pytest
from src.cadastro import gerar_novo_id, cadastrar_tarefa


def test_id_inicial():
    assert gerar_novo_id([]) == 1


def test_id_com_lacuna(tarefas):
    assert gerar_novo_id(tarefas) == 5


@pytest.mark.parametrize('prioridade', ['1','5'])
def test_cadastro_valido(entradas, prioridade, capsys):
    tarefas = []
    entradas('  Estudar  ', prioridade, '15/12/2026', '1')
    assert cadastrar_tarefa(tarefas) is True
    assert tarefas == [{'id':1, 'titulo':'Estudar', 'prioridade':int(prioridade), 'prazo':'15/12/2026', 'status':'Pendente'}]
    assert '[SUCESSO]' in capsys.readouterr().out


def test_titulo_vazio(entradas, tarefas, capsys):
    entradas('  ')
    antes = tarefas.copy()
    assert cadastrar_tarefa(tarefas) is False
    assert tarefas == antes
    assert 'em branco' in capsys.readouterr().out


def test_repetir_prioridade_prazo_status(entradas, tarefas, capsys):
    entradas('Nova', 'abc', '0', '6', '3', '31/02/2026', '15/12/2026', 'x', '2')
    assert cadastrar_tarefa(tarefas)
    assert tarefas[-1] == {'id':5, 'titulo':'Nova', 'prioridade':3, 'prazo':'15/12/2026', 'status':'Em andamento'}
    saida = capsys.readouterr().out
    assert saida.count('[ERRO]') == 5
