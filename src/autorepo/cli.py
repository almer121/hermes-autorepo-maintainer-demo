from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from autorepo.inspector import inspect_repository
from autorepo.repair import suggest_repairs
from autorepo.report import render_markdown_report


@dataclass(frozen=True)
class WorkflowResult:
    output_path: Path
    issues_detected: int
    repairs_suggested: int


def run_workflow(repo: Path | str, output: Path | str, tests_passed: bool = True) -> WorkflowResult:
    repo_path = Path(repo)
    output_path = Path(output)
    report = inspect_repository(repo_path)
    repairs = suggest_repairs(report)
    markdown = render_markdown_report(report, repairs, tests_passed=tests_passed)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")
    return WorkflowResult(output_path=output_path, issues_detected=len(report.issues), repairs_suggested=len(repairs))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run an agent-style repository maintenance scan and generate a report.")
    parser.add_argument("repo", type=Path, help="Repository path to inspect")
    parser.add_argument("--output", type=Path, default=Path("proof/agent-run-report.md"), help="Markdown report output path")
    parser.add_argument("--tests-passed", action="store_true", help="Mark verification as passed in the generated report")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result = run_workflow(args.repo, args.output, tests_passed=args.tests_passed)
    print(f"Report written: {result.output_path}")
    print(f"Issues detected: {result.issues_detected}")
    print(f"Repairs suggested: {result.repairs_suggested}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
