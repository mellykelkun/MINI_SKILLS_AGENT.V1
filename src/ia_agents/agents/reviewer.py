from __future__ import annotations

from ia_agents.agents.base import BaseAgent
from ia_agents.orchestrator.contracts import AgentContext


class ReviewerAgent(BaseAgent):
    def build_user_prompt(self, context: AgentContext) -> str:
        return f"""
Contexte feature:
{context.feature_request}

Architecture:
{context.architecture}

Code backend propose:
{context.backend_code}

Code frontend propose:
{context.frontend_code or 'Aucun code frontend fourni.'}

Mission:
Fais une review orientee qualite/risques.

Format attendu:
1) Bugs potentiels (ordre de severite)
2) Risques de regression
3) Qualite structurelle / lisibilite
4) Recommandations actionnables
5) Decision finale: READY / NEEDS_CHANGES
""".strip()
