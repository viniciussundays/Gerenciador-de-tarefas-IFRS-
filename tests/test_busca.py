import pytest
from src.busca import buscar_tarefa


@pytest.mark.parametrize('criterio,valor', [('1','PYTHON'), ('2','3'), ('3','1')])
def test_busca_encontra(tarefas, entradas, capsys, criterio, valor):
    entradas(criterio, valor)
    buscar_tarefa(tarefas)
    saida = capsys.readouterr().out
    assert 'Estudar Python' in saida
    assert 'Revisar SQL' not in saida


@pytest.mark.parametrize('criterio,valor,mensagem', [('1','inexistente','Título não encontrado'), ('2','1','Prioridade não encontrada'), ('3','3','Status não encontrado')])
def test_busca_sem_resultado(tarefas, entradas, capsys, criterio, valor, mensagem):
    entradas(criterio, valor, '2')
    buscar_tarefa(tarefas)
    assert mensagem in capsys.readouterr().out


def test_busca_vazia(capsys):
    buscar_tarefa([])
    assert 'Nenhuma tarefa cadastrada' in capsys.readouterr().out


def test_busca_voltar(tarefas, entradas, capsys):
    entradas('x', '9', '0')
    buscar_tarefa(tarefas)
    saida = capsys.readouterr().out
    assert 'Digite apenas números' in saida and 'Opção inválida' in saida


@pytest.mark.parametrize('sequencia', [('1','','nao existe','9','x','1','Python'), ('2','x','1','9','x','1','3'), ('3','3','9','x','1','1')])
def test_busca_repetir(tarefas, entradas, capsys, sequencia):
    entradas(*sequencia)
    buscar_tarefa(tarefas)
    assert 'Estudar Python' in capsys.readouterr().out
