Param()
$ErrorActionPreference = "Stop"
if (-not (Get-Command poetry -ErrorAction SilentlyContinue)) {
  Write-Error "Poetry não encontrado. Instale com: pipx install poetry  (ou python -m pip install --user poetry)"
}
Write-Host ">> poetry install" -ForegroundColor Cyan
poetry install --no-interaction --no-root
Write-Host ">> poetry build" -ForegroundColor Cyan
poetry build
Write-Host "Artefatos prontos em .\dist e entrypoint 'atividade1' definido." -ForegroundColor Green
