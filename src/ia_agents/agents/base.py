from __future__ import annotations

from dataclasses import dataclass

from ia_agents.config.models import AgentKind
from ia_agents.config.settings import AppSettings
from ia_agents.llm.ollama_client import ChatMessage, OllamaClient
from ia_agents.orchestrator.contracts import AgentContext, AgentOutput


@dataclass
class BaseAgent:
    name: str
    kind: AgentKind
    system_prompt: str
    client: OllamaClient
    settings: AppSettings

    def run(self, context: AgentContext) -> AgentOutput:
        model = self.settings.models.for_agent(self.kind)
        user_prompt = self.build_user_prompt(context)
        content = self.client.chat(
            model=model,
            messages=[
                ChatMessage(role="system", content=self.system_prompt),
                ChatMessage(role="user", content=user_prompt),
            ],
            temperature=self.settings.generation.temperature,
            num_predict=self.settings.generation.num_predict,
        )
        return AgentOutput(agent_name=self.name, model=model, content=content)

    def build_user_prompt(self, context: AgentContext) -> str:
        raise NotImplementedError
