from src.listagem import listar_tarefas


def test_lista_vazia(capsys):
    listar_tarefas([])
    assert 'Nenhuma tarefa cadastrada' in capsys.readouterr().out


def test_lista_com_tarefas(tarefas, capsys):
    listar_tarefas(tarefas)
    saida = capsys.readouterr().out
    assert 'ID: 001' in saida and 'Estudar Python' in saida
    assert 'ID: 004' in saida and 'Revisar SQL' in saida
    assert 'Prioridade: 5' in saida and '20/12/2026' in saida
