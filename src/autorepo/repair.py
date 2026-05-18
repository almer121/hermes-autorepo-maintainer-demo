from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from autorepo.inspector import RepositoryReport


@dataclass(frozen=True)
class RepairSuggestion:
    path: Path
    issue: str
    suggested_change: str
    confidence: str


def suggest_repairs(report: RepositoryReport) -> list[RepairSuggestion]:
    suggestions: list[RepairSuggestion] = []
    for issue in report.issues:
        message = issue.message.lower()
        if "calculate_total" in message or "tax" in message:
            suggestions.append(
                RepairSuggestion(
                    path=issue.path,
                    issue=issue.message,
                    suggested_change="Change return expression to `subtotal * (1 + tax_rate)` so the total includes the original subtotal plus tax.",
                    confidence="high",
                )
            )
        elif issue.kind == "todo-marker":
            suggestions.append(
                RepairSuggestion(
                    path=issue.path,
                    issue=issue.message,
                    suggested_change="Replace the TODO/FIXME marker with an implemented behavior and add a regression test for it.",
                    confidence="medium",
                )
            )
        elif issue.kind == "missing-tests":
            suggestions.append(
                RepairSuggestion(
                    path=issue.path,
                    issue=issue.message,
                    suggested_change="Create tests/test_<module>.py files covering the public behavior before refactoring production code.",
                    confidence="high",
                )
            )
    return suggestions
