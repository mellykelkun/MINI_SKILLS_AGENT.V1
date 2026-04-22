from __future__ import annotations

from pathlib import Path

from ia_agents.config.models import AgentKind
from ia_agents.config.settings import AppSettings
from ia_agents.llm.ollama_client import OllamaClient
from ia_agents.orchestrator.contracts import AgentContext, PipelineResult
from ia_agents.orchestrator.registry import build_agent_registry
from ia_agents.output.writer import GeneratedFileWriter


class PipelineRunner:
    def __init__(self, client: OllamaClient, settings: AppSettings) -> None:
        self.client = client
        self.settings = settings
        self.agents = build_agent_registry(client=client, settings=settings)

    def run_feature_pipeline(
        self,
        feature_request: str,
        target_path: str,
        include_frontend: bool = False,
        constraints: str = "",
    ) -> PipelineResult:
        context = AgentContext(feature_request=feature_request, project_constraints=constraints)
        result = PipelineResult()
        writer = GeneratedFileWriter(Path(target_path))

        architect_out = self.agents[AgentKind.ARCHITECT].run(context)
        context.architecture = architect_out.content
        result.architecture = architect_out.content
        result.trace.append(architect_out)

        backend_out = self.agents[AgentKind.BACKEND].run(context)
        context.backend_code = backend_out.content
        result.backend_code = backend_out.content
        result.trace.append(backend_out)
        result.emitted_files.extend(writer.write_file_blocks(backend_out.content))

        if include_frontend:
            frontend_out = self.agents[AgentKind.FRONTEND].run(context)
            context.frontend_code = frontend_out.content
            result.frontend_code = frontend_out.content
            result.trace.append(frontend_out)
            result.emitted_files.extend(writer.write_file_blocks(frontend_out.content))

        reviewer_out = self.agents[AgentKind.REVIEWER].run(context)
        context.review_report = reviewer_out.content
        result.review_report = reviewer_out.content
        result.trace.append(reviewer_out)

        tests_out = self.agents[AgentKind.TESTS].run(context)
        context.tests_code = tests_out.content
        result.tests_code = tests_out.content
        result.trace.append(tests_out)
        result.emitted_files.extend(writer.write_file_blocks(tests_out.content))

        result.emitted_files.append(
            writer.write_report(".ia_agents_reports/architecture.md", result.architecture)
        )
        result.emitted_files.append(
            writer.write_report(".ia_agents_reports/review.md", result.review_report)
        )

        return result

    def run_single_agent(
        self,
        agent_kind: AgentKind,
        feature_request: str,
        target_path: str,
        context_seed: str = "",
    ) -> PipelineResult:
        context = AgentContext(feature_request=feature_request)
        if agent_kind in {AgentKind.REVIEWER, AgentKind.TESTS}:
            context.backend_code = context_seed
            context.architecture = context_seed
        else:
            context.project_constraints = context_seed

        out = self.agents[agent_kind].run(context)
        result = PipelineResult(trace=[out])
        writer = GeneratedFileWriter(Path(target_path))

        if agent_kind == AgentKind.ARCHITECT:
            result.architecture = out.content
            result.emitted_files.append(
                writer.write_report(".ia_agents_reports/architecture.md", result.architecture)
            )
        elif agent_kind == AgentKind.BACKEND:
            result.backend_code = out.content
            result.emitted_files.extend(writer.write_file_blocks(out.content))
        elif agent_kind == AgentKind.FRONTEND:
            result.frontend_code = out.content
            result.emitted_files.extend(writer.write_file_blocks(out.content))
        elif agent_kind == AgentKind.REVIEWER:
            result.review_report = out.content
            result.emitted_files.append(
                writer.write_report(".ia_agents_reports/review.md", result.review_report)
            )
        elif agent_kind == AgentKind.TESTS:
            result.tests_code = out.content
            result.emitted_files.extend(writer.write_file_blocks(out.content))

        return result
