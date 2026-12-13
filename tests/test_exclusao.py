import pytest
from src.exclusao import remover_tarefa


def test_remover(tarefas, entradas, capsys):
    entradas('1','x',' S ')
    assert remover_tarefa(tarefas) is True
    assert [t['id'] for t in tarefas] == [4]
    assert '[SUCESSO]' in capsys.readouterr().out


def test_cancelar(tarefas, entradas):
    antes = tarefas.copy()
    entradas('1','n')
    assert remover_tarefa(tarefas) is False
    assert tarefas == antes


@pytest.mark.parametrize('id_invalido', ['abc','999','-1'])
def test_id_invalido(tarefas, entradas, id_invalido):
    antes = tarefas.copy()
    entradas(id_invalido)
    assert remover_tarefa(tarefas) is False
    assert tarefas == antes


def test_remover_lista_vazia():
    assert remover_tarefa([]) is False
