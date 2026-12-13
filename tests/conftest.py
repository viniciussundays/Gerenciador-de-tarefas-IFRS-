import pytest

@pytest.fixture
def tarefas():
    return [
        {"id": 1, "titulo": "Estudar Python", "prioridade": 3, "prazo": "15/12/2026", "status": "Pendente"},
        {"id": 4, "titulo": "Revisar SQL", "prioridade": 5, "prazo": "20/12/2026", "status": "Em andamento"},
    ]

@pytest.fixture
def entradas(monkeypatch):
    def simular(*valores):
        respostas = iter(valores)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(respostas))
    return simular

@pytest.fixture
def arquivo(tmp_path):
    return tmp_path / "tarefas.json"
