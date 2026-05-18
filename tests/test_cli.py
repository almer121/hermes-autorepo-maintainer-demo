from pathlib import Path

from autorepo.cli import run_workflow


def test_cli_workflow_generates_report_file(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "app.py").write_text("# FIXME: replace temporary implementation\nprint('x')\n", encoding="utf-8")
    output = tmp_path / "report.md"

    result = run_workflow(repo, output, tests_passed=True)

    assert result.output_path == output
    assert output.exists()
    content = output.read_text(encoding="utf-8")
    assert "Hermes AutoRepo Maintainer Report" in content
    assert "FIXME" in content or "TODO" in content
