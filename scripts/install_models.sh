#!/usr/bin/env bash
set -euo pipefail

PRIMARY_CODE_MODEL="${1:-qwen2.5-coder:7b}"
PRIMARY_REVIEW_MODEL="${2:-llama3.1:8b}"
FALLBACK_MODEL="${3:-qwen2.5-coder:3b}"

if ! command -v ollama >/dev/null 2>&1; then
  echo "Commande introuvable: ollama"
  exit 1
fi

echo "Verification du service Ollama..."
if ! ollama list >/dev/null 2>&1; then
  echo "Ollama indisponible. Lance 'ollama serve' puis relance ce script."
  exit 1
fi

echo "Pull modeles recommandes..."
ollama pull "$PRIMARY_CODE_MODEL"
ollama pull "$PRIMARY_REVIEW_MODEL"
ollama pull "$FALLBACK_MODEL"

echo "Modeles installes localement:"
ollama list
