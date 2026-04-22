from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AgentContext:
    feature_request: str
    project_constraints: str = ""
    architecture: str = ""
    backend_code: str = ""
    frontend_code: str = ""
    review_report: str = ""
    tests_code: str = ""
    extra: dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentOutput:
    agent_name: str
    model: str
    content: str


@dataclass
class PipelineResult:
    architecture: str = ""
    backend_code: str = ""
    frontend_code: str = ""
    review_report: str = ""
    tests_code: str = ""
    emitted_files: list[str] = field(default_factory=list)
    trace: list[AgentOutput] = field(default_factory=list)
