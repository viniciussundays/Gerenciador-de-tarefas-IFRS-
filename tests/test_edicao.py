import pytest
from src.edicao import editar_tarefa


def test_editar_todos_campos(tarefas, entradas, capsys):
    entradas('1','Novo título','5','31/12/2026','3')
    assert editar_tarefa(tarefas) is True
    assert tarefas[0] == {'id':1,'titulo':'Novo título','prioridade':5,'prazo':'31/12/2026','status':'Concluída'}
    assert '[SUCESSO]' in capsys.readouterr().out


def test_manter_campos(tarefas, entradas):
    antes = [t.copy() for t in tarefas]
    entradas('1','','','','')
    assert editar_tarefa(tarefas)
    assert tarefas == antes


def test_editar_repetir_invalidos(tarefas, entradas, capsys):
    entradas('1','Nova','x','6','2','31/02/2026','01/01/2027','9','2')
    assert editar_tarefa(tarefas)
    assert tarefas[0]['prioridade'] == 2 and tarefas[0]['prazo'] == '01/01/2027'
    assert capsys.readouterr().out.count('[ERRO]') == 4


@pytest.mark.parametrize('id_invalido', ['abc', '999', '-1'])
def test_id_invalido(tarefas, entradas, id_invalido):
    antes = [t.copy() for t in tarefas]
    entradas(id_invalido)
    assert editar_tarefa(tarefas) is False
    assert tarefas == antes


def test_editar_lista_vazia():
    assert editar_tarefa([]) is False
