from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class AgentKind(str, Enum):
    ARCHITECT = "architect"
    BACKEND = "backend"
    FRONTEND = "frontend"
    REVIEWER = "reviewer"
    TESTS = "tests"


@dataclass(frozen=True)
class ModelRouting:
    architect: str
    backend: str
    frontend: str
    reviewer: str
    tests: str
    fallback: str

    def for_agent(self, kind: AgentKind) -> str:
        mapping = {
            AgentKind.ARCHITECT: self.architect,
            AgentKind.BACKEND: self.backend,
            AgentKind.FRONTEND: self.frontend,
            AgentKind.REVIEWER: self.reviewer,
            AgentKind.TESTS: self.tests,
        }
        return mapping.get(kind, self.fallback)
