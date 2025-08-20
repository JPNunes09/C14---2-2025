Blackjack

Este projeto implementa um jogo de Blackjack (21), usando Python, Poetry e a API pública Deck of Cards.  
Se a API não estiver disponível, o jogo funciona em modo offline com um baralho local.

Instalar dependências

No terminal do VS Code, execute:
poetry install
Isso criará o ambiente virtual do projeto.

Execução

Para rodar o jogo
poetry run atividade1

Para forçar modo offline
poetry run atividade1 --offline

No jogo:
Digite h para Hit (comprar carta).
Digite s para Stand (parar).

Build do Projeto
Windows (PowerShell integrado do VS Code)
powershell -ExecutionPolicy Bypass -File .\build.ps1
Os artefatos (`.whl` e `.tar.gz`) serão gerados na pasta `dist/`.

Testes
poetry run pytest -q

 Estrutura

atividade1/cli.py         # CLI principal
atividade1/api.py         # Deck of Cards API (com versão offline)
atividade1/blackjack.py   # Regras e cálculo de pontos
tests/test_blackjack.py   # Testes com pytest
pyproject.toml            # Configuração Poetry
build.sh / build.ps1      # Scripts de build automatizado
