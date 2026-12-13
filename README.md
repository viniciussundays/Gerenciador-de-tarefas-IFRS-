# Gerenciador de Tarefas — IFRS | QA Automation

Projeto acadêmico em Python para gerenciar tarefas pelo terminal, com persistência JSON. Versão refatorada a partir do código completo compartilhado em 13/12/2026, preservando a lógica e os menus originais do trabalho em grupo.

## Funcionalidades

- Cadastro com ID, título, prioridade de 1 a 5, prazo dd/mm/aaaa e status.
- Listagem, busca por título/prioridade/status, edição e exclusão com confirmação.
- Persistência em JSON; leitura de arquivo inexistente ou JSON inválido retorna lista vazia (comportamento original).

## Executar no PyCharm ou terminal

Python 3.10+ para a aplicação; Python 3.12 ou 3.13 recomendado para os testes e dependências. Abra a pasta raiz do projeto. No terminal PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Se estiver usando um interpretador virtual já configurado no PyCharm, basta `python -m pip install -r requirements.txt` e `python main.py`.

Por padrão, um arquivo `tarefas.json` existente na raiz tem precedência sobre `data/tarefas.json`, para preservar os dados da versão anterior. Se não existir, o arquivo em `data/` será criado no primeiro cadastro. Não substitua seu JSON real por um arquivo de exemplo. É possível selecionar outro arquivo com `python main.py --arquivo caminho.json` (o diretório pai deve existir). A entrada antiga `python gerenciador_tarefas.py` também funciona.

## Executar os testes

```powershell
python -m pytest -v
python -m pytest -m integration
python -m pytest -m e2e
python -m pytest -m "not integration and not e2e"
python -m pytest --cov=src --cov-report=term-missing --cov-report=html --cov-report=xml --junitxml=junit.xml
```

Se o ambiente virtual não estiver ativo, use `.\.venv\Scripts\python.exe` no lugar de `python`. Abra `htmlcov/index.html` para visualizar a cobertura.

## Arquitetura e estratégia de teste

| Módulo | Responsabilidade | Testes |
|---|---|---|
| `persistencia.py` | Leitura/escrita JSON | Arquivo ausente, inválido, formatos, acentuação e atualização |
| `validacoes.py` | Datas e status | Limites de calendário, opções inválidas e válidas |
| `cadastro.py` | Cadastro e ID | Valores limites, campos obrigatórios e repetição de entradas |
| `listagem.py` | Exibição | Lista vazia e registros formatados |
| `busca.py` | Pesquisa | Filtros, correspondência parcial, ausência de resultados e tentativas |
| `edicao.py` | Atualização | Campos alterados, manutenção dos valores, IDs inválidos |
| `exclusao.py` | Remoção | Confirmação, cancelamento e IDs inválidos |
| `menu.py` | Integração dos módulos | CRUD com persistência; mock verifica ausência de gravação ao cancelar |
| `main.py` | Entrada CLI | Teste E2E executa o processo real e verifica JSON após reinícios |

Os testes usam Arrange, Act, Assert, fixtures, parametrização, `monkeypatch` para simular input, `capsys` para verificar saída e `tmp_path` para isolar arquivos. `Mock` verifica efeitos colaterais no teste de integração. O teste E2E utiliza `subprocess`, sem Selenium ou Cypress, pois não há navegador.

## Integração contínua (CI)

O workflow `.github/workflows/tests.yml` executa os testes em Python 3.12 em pushes, pull requests e acionamento manual. Gera relatórios JUnit e de cobertura XML como artefatos. É configuração de CI, não de deploy (CD). Para verificar a execução remota, consulte a aba Actions.

## Resultado local desta entrega

- 67 casos executados, 67 aprovados (64 testes de funções/módulos com I/O simulado ou temporário, 2 de integração e 1 E2E).
- 324 de 328 linhas executáveis dos módulos `src/` cobertas (98,78%, arredondado para 99%). Cobertura de linhas, não de ramificações; `main.py` não está incluído na métrica.
- Ambiente: Linux, Python 3.13.5, pytest 9.0.2 e pytest-cov 7.0.0. Não executado no Windows ou no GitHub Actions nesta entrega.

## Limitações conhecidas

A lógica original de persistência não valida o esquema de cada tarefa nem protege o arquivo contra interrupções durante a escrita; permissões de arquivo, JSON com registros de esquema inválido, concorrência, EOF do terminal e recuperação de dados são melhorias futuras. A geração de ID utiliza o maior ID existente + 1, não um contador histórico. Os testes documentam o comportamento atual, não garantem ausência de bugs. O arquivo de dados real não é incluído no pacote.

## Autoria

Trabalho original em grupo do IFRS: Vinicius (persistência), Stefano (cadastro e ID), Karine (listagem e busca), Guilherme (edição, exclusão e menu). Refatoração e suíte de testes preparadas com assistência de IA; revisar antes de apresentar como portfólio.
