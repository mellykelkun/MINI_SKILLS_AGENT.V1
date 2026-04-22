from __future__ import annotations

from pathlib import Path
import re


FILE_BLOCK_PATTERN = re.compile(
    r"```file:(?P<path>[^\n]+)\n(?P<content>.*?)```",
    re.DOTALL,
)


class GeneratedFileWriter:
    def __init__(self, target_root: Path) -> None:
        self.target_root = target_root

    def write_file_blocks(self, text: str) -> list[str]:
        emitted: list[str] = []
        for match in FILE_BLOCK_PATTERN.finditer(text):
            relative_path = match.group("path").strip().replace("\\", "/")
            content = match.group("content").rstrip() + "\n"

            destination = self.target_root / relative_path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")
            emitted.append(str(destination))
        return emitted

    def write_report(self, relative_path: str, content: str) -> str:
        destination = self.target_root / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content.rstrip() + "\n", encoding="utf-8")
        return str(destination)
