from __future__ import annotations

from autorepo.inspector import RepositoryReport
from autorepo.repair import RepairSuggestion


def render_markdown_report(report: RepositoryReport, repairs: list[RepairSuggestion], tests_passed: bool) -> str:
    lines: list[str] = [
        "# Hermes AutoRepo Maintainer Report",
        "",
        "## Scan Summary",
        f"- Repository: `{report.root}`",
        f"- Total files scanned: {report.total_files}",
        f"- Python files scanned: {report.python_files}",
        f"- TODO/FIXME markers: {report.todo_markers}",
        f"- Issues detected: {len(report.issues)}",
        "",
        "## Issues",
    ]

    if report.issues:
        for issue in report.issues:
            location = f"{issue.path}:{issue.line}" if issue.line else str(issue.path)
            lines.append(f"- [{issue.kind}] `{location}` — {issue.message}")
    else:
        lines.append("- No issues detected.")

    lines.extend(["", "## Repair Suggestions"])
    if repairs:
        for repair in repairs:
            lines.append(f"- `{repair.path}` ({repair.confidence}) — {repair.suggested_change}")
    else:
        lines.append("- No repair suggestions required.")

    lines.extend(
        [
            "",
            "## Verification",
            f"- Verification: {'PASS' if tests_passed else 'FAIL'}",
            "- Workflow: repository scan → issue detection → repair suggestion → test verification → markdown report",
            "",
        ]
    )
    return "\n".join(lines)
