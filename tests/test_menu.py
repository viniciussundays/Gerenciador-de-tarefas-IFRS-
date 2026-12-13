from unittest.mock import Mock
import pytest
from src import menu
from src.persistencia import carregar_dados, salvar_dados


@pytest.mark.integration
def test_menu_crud_persistencia(arquivo, entradas, capsys):
    entradas('abc','9','1','Estudar','3','15/12/2026','1','2','5','1','estudar','3','1','Revisar','','','3','6')
    menu.main(arquivo)
    assert carregar_dados(arquivo) == [{'id':1,'titulo':'Revisar','prioridade':3,'prazo':'15/12/2026','status':'Concluída'}]
    saida = capsys.readouterr().out
    assert 'Opção inválida' in saida and 'Formato inválido' in saida
    assert 'Título encontrado' in saida
    entradas('4','1','s','6')
    menu.main(arquivo)
    assert carregar_dados(arquivo) == []


@pytest.mark.integration
def test_cancelamentos_nao_salvam(monkeypatch, arquivo, entradas, tarefas):
    salvar_dados(arquivo, tarefas)
    salvar = Mock(wraps=menu.salvar_dados)
    monkeypatch.setattr(menu, 'salvar_dados', salvar)
    entradas('1','','3','999','4','1','n','6')
    menu.main(arquivo)
    salvar.assert_not_called()
    assert carregar_dados(arquivo) == tarefas
