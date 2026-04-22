from __future__ import annotations

from ia_agents.agents.base import BaseAgent
from ia_agents.orchestrator.contracts import AgentContext


class ArchitectAgent(BaseAgent):
    def build_user_prompt(self, context: AgentContext) -> str:
        constraints = context.project_constraints or "Aucune contrainte supplementaire."
        return f"""
Contexte:
- Feature: {context.feature_request}
- Contraintes: {constraints}

Mission:
Produis une proposition d architecture logicielle orientee implementation locale.

Format attendu:
1) Resume fonctionnel
2) Architecture technique (composants, flux, API)
3) Contrat de donnees principal
4) Plan d implementation par etapes
5) Risques + mitigations

Exigences:
- Reponse concise mais actionnable
- Eviter les dependances cloud
- Prioriser la maintenabilite
""".strip()
