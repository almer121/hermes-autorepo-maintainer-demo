from autorepo.report import render_markdown_report
from autorepo.inspector import Issue, RepositoryReport
from autorepo.repair import RepairSuggestion
from pathlib import Path


def test_report_contains_summary_issues_repairs_and_verification():
    repo_report = RepositoryReport(
        root=Path("/repo"),
        total_files=3,
        python_files=2,
        todo_markers=1,
        issues=[Issue("todo-marker", Path("app.py"), 1, "TODO marker found")],
    )
    repairs = [
        RepairSuggestion(
            path=Path("app.py"),
            issue="TODO marker found",
            suggested_change="Replace TODO with implemented validation.",
            confidence="medium",
        )
    ]

    markdown = render_markdown_report(repo_report, repairs, tests_passed=True)

    assert "# Hermes AutoRepo Maintainer Report" in markdown
    assert "Total files scanned: 3" in markdown
    assert "TODO marker found" in markdown
    assert "Replace TODO" in markdown
    assert "Verification: PASS" in markdown
