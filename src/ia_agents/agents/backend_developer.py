from __future__ import annotations

from ia_agents.agents.base import BaseAgent
from ia_agents.orchestrator.contracts import AgentContext


class BackendDeveloperAgent(BaseAgent):
    def build_user_prompt(self, context: AgentContext) -> str:
        return f"""
Contexte feature:
{context.feature_request}

Architecture retenue:
{context.architecture}

Mission:
Genere une implementation backend complete.

Important:
- Produis du code en blocs markdown avec chemin de fichier explicite.
- Utilise ce format strict pour chaque fichier:
```file:path/vers/fichier.py
<contenu complet>
```
- Pas de pseudo code.
- Inclure la structure minimale de dossiers et les points d entree.
""".strip()
