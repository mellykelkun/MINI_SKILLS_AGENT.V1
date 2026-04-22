param(
    [string]$PrimaryCodeModel = "qwen2.5-coder:7b",
    [string]$PrimaryReviewModel = "llama3.1:8b",
    [string]$FallbackModel = "qwen2.5-coder:3b"
)

$ErrorActionPreference = "Stop"

function Assert-Command {
    param([string]$Name)
    if (-not (Get-Command $Name -ErrorAction SilentlyContinue)) {
        throw "Commande introuvable: $Name"
    }
}

Assert-Command -Name "ollama"

Write-Host "Verification du service Ollama..."
try {
    ollama list | Out-Null
} catch {
    Write-Host "Ollama semble indisponible. Lance 'ollama serve' puis relance ce script."
    throw
}

Write-Host "Pull modeles recommandes..."
ollama pull $PrimaryCodeModel
ollama pull $PrimaryReviewModel
ollama pull $FallbackModel

Write-Host "Modeles installes localement:"
ollama list
