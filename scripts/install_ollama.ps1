$ErrorActionPreference = "Stop"

if (Get-Command ollama -ErrorAction SilentlyContinue) {
    Write-Host "Ollama est deja installe."
    ollama --version
    exit 0
}

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw "winget introuvable. Installe Ollama manuellement depuis https://ollama.com/download/windows"
}

Write-Host "Installation Ollama via winget..."
winget install --id Ollama.Ollama -e --accept-package-agreements --accept-source-agreements

Write-Host "Verification installation..."
if (-not (Get-Command ollama -ErrorAction SilentlyContinue)) {
    throw "Installation terminee mais commande ollama introuvable dans le PATH."
}

ollama --version
Write-Host "Ollama installe. Lance ensuite 'ollama serve' si necessaire."
