from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Issue:
    kind: str
    path: Path
    line: int
    message: str


@dataclass(frozen=True)
class RepositoryReport:
    root: Path
    total_files: int
    python_files: int
    todo_markers: int
    issues: list[Issue] = field(default_factory=list)


IGNORED_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", "node_modules"}
MARKERS = ("TODO", "FIXME")


def inspect_repository(root: Path | str) -> RepositoryReport:
    root_path = Path(root).resolve()
    files = [path for path in root_path.rglob("*") if path.is_file() and not _is_ignored(path)]
    python_files = [path for path in files if path.suffix == ".py"]
    issues: list[Issue] = []
    todo_markers = 0

    for path in python_files:
        relative = path.relative_to(root_path)
        if _is_test_file(relative):
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for index, line in enumerate(lines, start=1):
            if _line_contains_action_marker(line):
                todo_markers += 1
                marker = "FIXME" if "FIXME" in line else "TODO"
                issues.append(
                    Issue(
                        kind="todo-marker",
                        path=relative,
                        line=index,
                        message=f"{marker} marker found: {line.strip()}",
                    )
                )

    if python_files and not _has_tests(root_path):
        issues.append(
            Issue(
                kind="missing-tests",
                path=Path("tests"),
                line=0,
                message="Python modules found but no test files were detected.",
            )
        )

    return RepositoryReport(
        root=root_path,
        total_files=len(files),
        python_files=len(python_files),
        todo_markers=todo_markers,
        issues=issues,
    )


def _is_ignored(path: Path) -> bool:
    return any(part in IGNORED_DIRS for part in path.parts)


def _has_tests(root: Path) -> bool:
    return any(path.name.startswith("test_") and path.suffix == ".py" for path in root.rglob("*.py") if not _is_ignored(path))


def _is_test_file(relative_path: Path) -> bool:
    return relative_path.name.startswith("test_") or "tests" in relative_path.parts


def _line_contains_action_marker(line: str) -> bool:
    stripped = line.strip()
    if not stripped.startswith("#"):
        return False
    return any(marker in stripped for marker in MARKERS)
