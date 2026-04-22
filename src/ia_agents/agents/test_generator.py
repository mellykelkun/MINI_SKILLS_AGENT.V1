from __future__ import annotations

from ia_agents.agents.base import BaseAgent
from ia_agents.orchestrator.contracts import AgentContext


class TestGeneratorAgent(BaseAgent):
    def build_user_prompt(self, context: AgentContext) -> str:
        return f"""
Contexte feature:
{context.feature_request}

Architecture:
{context.architecture}

Code backend:
{context.backend_code}

Mission:
Genere des tests pertinents pour valider le comportement principal.

Important:
- Produis du code en blocs markdown avec chemin de fichier explicite.
- Format strict:
```file:path/vers/test_file.py
<contenu complet>
```
- Couvre cas nominal + cas erreur principaux.
""".strip()
