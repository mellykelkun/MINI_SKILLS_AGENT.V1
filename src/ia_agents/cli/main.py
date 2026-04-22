from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from ia_agents.config.models import AgentKind
from ia_agents.config.settings import get_settings
from ia_agents.llm.ollama_client import OllamaClient, OllamaError
from ia_agents.orchestrator.pipeline import PipelineRunner

app = typer.Typer(help="Orchestrateur local de mini-agents IA (Ollama)")
console = Console()


def _build_runner() -> PipelineRunner:
    settings = get_settings()
    client = OllamaClient(
        base_url=settings.ollama.base_url,
        timeout_seconds=settings.ollama.timeout_seconds,
        max_retries=settings.ollama.max_retries,
    )
    return PipelineRunner(client=client, settings=settings)


def _validate_target_path(target_path: str) -> Path:
    target = Path(target_path).expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)
    return target


def _print_result_sections(result) -> None:
    if result.architecture:
        console.print(Panel(result.architecture, title="Architecture", border_style="cyan"))

    if result.backend_code:
        console.print(Panel(result.backend_code, title="Code Backend", border_style="green"))

    if result.frontend_code:
        console.print(Panel(result.frontend_code, title="Code Frontend", border_style="green"))

    if result.review_report:
        console.print(Panel(result.review_report, title="Review", border_style="yellow"))

    if result.tests_code:
        console.print(Panel(result.tests_code, title="Tests", border_style="magenta"))

    if result.emitted_files:
        table = Table(title="Fichiers ecrits")
        table.add_column("Path", style="white")
        for path in result.emitted_files:
            table.add_row(path)
        console.print(table)


@app.command("feature")
def feature_pipeline(
    feature_request: str = typer.Argument(..., help="Description de la feature a implementer."),
    target_path: str = typer.Option(
        ".",
        "--target-path",
        "-t",
        help="Dossier cible ou ecrire les fichiers generes.",
    ),
    include_frontend: bool = typer.Option(
        False,
        "--include-frontend",
        help="Active l agent frontend dans le pipeline.",
    ),
    constraints: str = typer.Option(
        "",
        "--constraints",
        help="Contraintes supplementaires a injecter dans la conception.",
    ),
) -> None:
    target = _validate_target_path(target_path)
    runner = _build_runner()
    try:
        result = runner.run_feature_pipeline(
            feature_request=feature_request,
            target_path=str(target),
            include_frontend=include_frontend,
            constraints=constraints,
        )
    except OllamaError as exc:
        raise typer.Exit(code=_render_error(str(exc)))

    _print_result_sections(result)


@app.command("run-agent")
def run_agent(
    agent: AgentKind = typer.Argument(..., help="Agent a executer (architect, backend, frontend, reviewer, tests)."),
    feature_request: str = typer.Argument(..., help="Description de la tache."),
    target_path: str = typer.Option(
        ".",
        "--target-path",
        "-t",
        help="Dossier cible ou ecrire les fichiers generes.",
    ),
    context_seed_file: str = typer.Option(
        "",
        "--context-seed-file",
        help="Fichier texte optionnel pour amorcer le contexte de l agent.",
    ),
) -> None:
    target = _validate_target_path(target_path)
    seed = ""
    if context_seed_file:
        seed = Path(context_seed_file).expanduser().read_text(encoding="utf-8")

    runner = _build_runner()
    try:
        result = runner.run_single_agent(
            agent_kind=agent,
            feature_request=feature_request,
            target_path=str(target),
            context_seed=seed,
        )
    except OllamaError as exc:
        raise typer.Exit(code=_render_error(str(exc)))

    _print_result_sections(result)


@app.command("review")
def review_only(
    feature_request: str = typer.Argument(..., help="Description de la feature."),
    code_file: str = typer.Option(
        ...,
        "--code-file",
        "-c",
        help="Fichier contenant le code a reviewer.",
    ),
    target_path: str = typer.Option(
        ".",
        "--target-path",
        "-t",
        help="Dossier cible pour le rapport.",
    ),
) -> None:
    code_text = Path(code_file).expanduser().read_text(encoding="utf-8")
    runner = _build_runner()

    try:
        result = runner.run_single_agent(
            agent_kind=AgentKind.REVIEWER,
            feature_request=feature_request,
            target_path=str(_validate_target_path(target_path)),
            context_seed=code_text,
        )
    except OllamaError as exc:
        raise typer.Exit(code=_render_error(str(exc)))

    _print_result_sections(result)


@app.command("generate-tests")
def generate_tests(
    feature_request: str = typer.Argument(..., help="Description de la feature."),
    code_file: str = typer.Option(
        ...,
        "--code-file",
        "-c",
        help="Fichier contenant le code source principal.",
    ),
    target_path: str = typer.Option(
        ".",
        "--target-path",
        "-t",
        help="Dossier cible des tests generes.",
    ),
) -> None:
    code_text = Path(code_file).expanduser().read_text(encoding="utf-8")
    runner = _build_runner()

    try:
        result = runner.run_single_agent(
            agent_kind=AgentKind.TESTS,
            feature_request=feature_request,
            target_path=str(_validate_target_path(target_path)),
            context_seed=code_text,
        )
    except OllamaError as exc:
        raise typer.Exit(code=_render_error(str(exc)))

    _print_result_sections(result)


@app.command("models")
def list_models() -> None:
    settings = get_settings()
    client = OllamaClient(
        base_url=settings.ollama.base_url,
        timeout_seconds=settings.ollama.timeout_seconds,
        max_retries=settings.ollama.max_retries,
    )

    try:
        available = set(client.list_models())
    except OllamaError as exc:
        raise typer.Exit(code=_render_error(str(exc)))

    table = Table(title="Modeles configures")
    table.add_column("Role", style="cyan")
    table.add_column("Modele", style="white")
    table.add_column("Present localement", style="green")

    required = {
        "architect": settings.models.architect,
        "backend": settings.models.backend,
        "frontend": settings.models.frontend,
        "reviewer": settings.models.reviewer,
        "tests": settings.models.tests,
        "fallback": settings.models.fallback,
    }

    for role, model in required.items():
        table.add_row(role, model, "oui" if model in available else "non")

    console.print(table)


@app.command("doctor")
def doctor() -> None:
    settings = get_settings()
    client = OllamaClient(
        base_url=settings.ollama.base_url,
        timeout_seconds=settings.ollama.timeout_seconds,
        max_retries=settings.ollama.max_retries,
    )

    console.print(Panel("Verification environnement local", title="Doctor", border_style="blue"))

    try:
        models = client.list_models()
    except OllamaError as exc:
        raise typer.Exit(code=_render_error(str(exc)))

    console.print(f"Ollama joignable: {settings.ollama.base_url}")
    console.print(f"Modeles detectes: {len(models)}")

    required = [
        settings.models.architect,
        settings.models.backend,
        settings.models.reviewer,
        settings.models.tests,
    ]
    missing = [m for m in required if m not in models]

    if missing:
        console.print("Modeles manquants:")
        for model in missing:
            console.print(f"- {model}")
        raise typer.Exit(code=1)

    console.print("Environnement pret.")


def _render_error(message: str) -> int:
    console.print(Panel(message, title="Erreur", border_style="red"))
    return 1


if __name__ == "__main__":
    app()
