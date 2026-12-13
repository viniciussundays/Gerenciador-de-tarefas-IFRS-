import pytest
from src.validacoes import validar_data, selecionar_status


@pytest.mark.parametrize('data', ['01/01/2026', '29/02/2024', '31/12/2026'])
def test_data_valida(data):
    assert validar_data(data) is True


@pytest.mark.parametrize('data', ['29/02/2026', '31/04/2026', '00/12/2026', '15/13/2026', '1/01/2026', '2026-12-15', '15122026', 'aa/bb/cccc', ''])
def test_data_invalida(data):
    assert validar_data(data) is False


@pytest.mark.parametrize('opcao,esperado', [('1','Pendente'), ('2','Em andamento'), ('3','Concluída')])
def test_status(opcao, esperado, entradas):
    entradas(opcao)
    assert selecionar_status() == esperado


def test_status_invalido_repetir(entradas, capsys):
    entradas('9', '3')
    assert selecionar_status() == 'Concluída'
    assert 'Status inválido' in capsys.readouterr().out


def test_manter_status(entradas):
    entradas('')
    assert selecionar_status('Pendente') == 'Pendente'
