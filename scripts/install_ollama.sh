#!/usr/bin/env bash
set -euo pipefail

if command -v ollama >/dev/null 2>&1; then
  echo "Ollama est deja installe"
  ollama --version
  exit 0
fi

echo "Installation Ollama (Linux/macOS)"
curl -fsSL https://ollama.com/install.sh | sh

echo "Verification installation"
if ! command -v ollama >/dev/null 2>&1; then
  echo "Ollama installe mais non detecte dans le PATH courant"
  exit 1
fi

ollama --version
echo "Ollama installe. Lance 'ollama serve' si necessaire"
