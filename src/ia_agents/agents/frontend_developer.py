from __future__ import annotations

from ia_agents.agents.base import BaseAgent
from ia_agents.orchestrator.contracts import AgentContext


class FrontendDeveloperAgent(BaseAgent):
    def build_user_prompt(self, context: AgentContext) -> str:
        return f"""
Contexte feature:
{context.feature_request}

Architecture retenue:
{context.architecture}

Mission:
Genere une proposition frontend optionnelle coherente avec le backend.

Important:
- Produis du code en blocs markdown avec chemin de fichier explicite.
- Format strict:
```file:path/vers/fichier.tsx
<contenu complet>
```
- Focus sur un frontend simple, maintainable, et mobile-first.
""".strip()
