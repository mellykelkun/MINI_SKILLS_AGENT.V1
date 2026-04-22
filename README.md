# IA Agents (Local-Only)

Systeme local de mini-agents IA pour generation de code, review et tests, pilote via CLI.
Aucun abonnement cloud requis: runtime local via Ollama.

## Stack retenue

- OS cible: Windows + WSL
- Langage: Python
- CLI: Typer
- LLM local: Ollama (API HTTP locale)
- Orchestration: pipeline maison minimaliste

## Capacites

- Pipeline complet: architecte -> backend -> reviewer -> generateur de tests
- Agent frontend disponible mais optionnel (desactive par defaut)
- Ecriture directe dans le dossier cible
- Rapports architecture/review dans `.ia_agents_reports/`
- Commandes de diagnostic (`doctor`, `models`)

## Arborescence

```text
.
├── .env.example
├── .vscode/
│   ├── launch.json
│   └── tasks.json
├── pyproject.toml
├── requirements.txt
├── scripts/
│   ├── install_ollama.ps1
│   ├── install_ollama.sh
│   ├── install_models.ps1
│   └── install_models.sh
└── src/
    └── ia_agents/
        ├── agents/
        │   ├── architect.py
        │   ├── backend_developer.py
        │   ├── base.py
        │   ├── frontend_developer.py
        │   ├── reviewer.py
        │   └── test_generator.py
        ├── cli/
        │   └── main.py
        ├── config/
        │   ├── models.py
        │   └── settings.py
        ├── llm/
        │   └── ollama_client.py
        ├── orchestrator/
        │   ├── contracts.py
        │   ├── pipeline.py
        │   └── registry.py
        └── output/
            └── writer.py
```

## Installation (2-3 commandes)

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
```

### WSL / Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Installation Ollama

### Windows

```powershell
.\scripts\install_ollama.ps1
```

### WSL/Linux/macOS

```bash
bash scripts/install_ollama.sh
```

## Installation des modeles Ollama

Prerequis:
- Ollama installe
- Service local actif (`ollama serve`)

### Windows

```powershell
.\scripts\install_models.ps1
```

### WSL/Linux/macOS

```bash
bash scripts/install_models.sh
```

Modeles recommandes pour machine 8 Go RAM:
- `qwen2.5-coder:7b` (generation code)
- `llama3.1:8b` (review) si supporte
- `qwen2.5-coder:3b` (fallback)

## Configuration

Copier `.env.example` vers `.env` puis ajuster si besoin:

- `OLLAMA_BASE_URL`
- `MODEL_*`
- `DEFAULT_TEMPERATURE`
- `DEFAULT_NUM_PREDICT`

## Commandes CLI

### Pipeline feature complet

```bash
ia-agents feature "Creer une API todo list en FastAPI" --target-path .
```

Avec agent frontend:

```bash
ia-agents feature "Creer une app notes" --include-frontend --target-path .
```

### Agent unique

```bash
ia-agents run-agent architect "Concevoir une API de facturation" --target-path .
ia-agents run-agent backend "Implementer endpoints users" --target-path .
```

### Review seule

```bash
ia-agents review "Review API auth" --code-file app/main.py --target-path .
```

### Generation de tests seule

```bash
ia-agents generate-tests "Ajouter tests login" --code-file app/main.py --target-path .
```

### Diagnostic local

```bash
ia-agents doctor
ia-agents models
```

## Exemple d appel typique

```bash
ia-agents feature "Creer une API todo list en FastAPI" --target-path .
```

Sortie attendue:
- Section architecture
- Section code backend (et frontend si active)
- Section review
- Section tests
- Liste des fichiers ecrits

## Integration VS Code

Taches fournies:
- `IA Agents: Feature Pipeline` (prompt interactif)
- `IA Agents: Doctor`
- `IA Agents: Models`

Debug fourni:
- `IA Agents CLI: Feature` via `launch.json`

## Notes de conception

- Orchestrateur modulaire et extensible: ajout d un skill via registre d agents.
- Echanges inter-agents via contrats de donnees simples.
- Runtime strictement local: aucune dependance a un service cloud.

## Limites et recommandations

- Sur 8 Go RAM, preferer le fallback 3b en cas de latence ou OOM.
- La qualite de sortie depend du modele local et du prompt utilisateur.
- Pour production, ajouter des garde-fous de merge (CI, lint, tests automatiques).
