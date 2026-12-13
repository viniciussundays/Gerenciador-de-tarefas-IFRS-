import json
import os
from pathlib import Path
import subprocess
import sys
import pytest

RAIZ = Path(__file__).resolve().parents[1]


def executar(arquivo, *entradas):
    return subprocess.run([sys.executable, str(RAIZ / 'main.py'), '--arquivo', str(arquivo)], input='\n'.join(entradas)+'\n', capture_output=True, text=True, encoding='utf-8', env={**os.environ, 'PYTHONIOENCODING':'utf-8'}, timeout=10, cwd=RAIZ, check=True)


@pytest.mark.e2e
def test_ciclo_com_reinicio(arquivo):
    primeira = executar(arquivo, '1','Revisão QA','5','15/12/2026','1','6')
    assert '[SUCESSO]' in primeira.stdout
    assert json.loads(arquivo.read_text(encoding='utf-8'))[0]['titulo'] == 'Revisão QA'
    segunda = executar(arquivo,'2','5','1','QA','3','1','Revisão final','','','3','6')
    assert 'Revisão QA' in segunda.stdout and 'Título encontrado' in segunda.stdout
    assert json.loads(arquivo.read_text(encoding='utf-8'))[0]['status'] == 'Concluída'
    terceira = executar(arquivo,'4','1','s','2','6')
    assert 'Nenhuma tarefa cadastrada' in terceira.stdout
    assert json.loads(arquivo.read_text(encoding='utf-8')) == []
