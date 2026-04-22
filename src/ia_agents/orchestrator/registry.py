from __future__ import annotations

from ia_agents.agents.architect import ArchitectAgent
from ia_agents.agents.backend_developer import BackendDeveloperAgent
from ia_agents.agents.frontend_developer import FrontendDeveloperAgent
from ia_agents.agents.reviewer import ReviewerAgent
from ia_agents.agents.test_generator import TestGeneratorAgent
from ia_agents.config.models import AgentKind
from ia_agents.config.settings import AppSettings
from ia_agents.llm.ollama_client import OllamaClient


def build_agent_registry(client: OllamaClient, settings: AppSettings) -> dict[AgentKind, object]:
    return {
        AgentKind.ARCHITECT: ArchitectAgent(
            name="architect",
            kind=AgentKind.ARCHITECT,
            system_prompt=(
                "Tu es un architecte logiciel senior. "
                "Tu proposes des architectures pragmatiques, modulaires et locales."
            ),
            client=client,
            settings=settings,
        ),
        AgentKind.BACKEND: BackendDeveloperAgent(
            name="backend-developer",
            kind=AgentKind.BACKEND,
            system_prompt=(
                "Tu es un developpeur backend expert. "
                "Tu livres du code executable, propre, et structure en fichiers."
            ),
            client=client,
            settings=settings,
        ),
        AgentKind.FRONTEND: FrontendDeveloperAgent(
            name="frontend-developer",
            kind=AgentKind.FRONTEND,
            system_prompt=(
                "Tu es un developpeur frontend expert. "
                "Tu proposes une UI claire, maintainable et responsive."
            ),
            client=client,
            settings=settings,
        ),
        AgentKind.REVIEWER: ReviewerAgent(
            name="reviewer",
            kind=AgentKind.REVIEWER,
            system_prompt=(
                "Tu es un reviewer strict oriente qualite. "
                "Tu detectes les risques techniques et les regressions."
            ),
            client=client,
            settings=settings,
        ),
        AgentKind.TESTS: TestGeneratorAgent(
            name="test-generator",
            kind=AgentKind.TESTS,
            system_prompt=(
                "Tu es un ingenieur QA automatisation. "
                "Tu generes des tests robustes et actionnables."
            ),
            client=client,
            settings=settings,
        ),
    }
