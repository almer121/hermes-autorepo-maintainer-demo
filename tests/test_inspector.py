from pathlib import Path

from autorepo.inspector import inspect_repository


def test_inspector_finds_python_files_and_markers(tmp_path):
    source = tmp_path / "app.py"
    source.write_text("# TODO: refactor\nprint('hello')\n", encoding="utf-8")

    report = inspect_repository(tmp_path)

    assert report.root == tmp_path
    assert report.total_files == 1
    assert report.python_files == 1
    assert report.todo_markers == 1
    assert report.issues[0].kind == "todo-marker"
    assert report.issues[0].path == Path("app.py")


def test_inspector_flags_missing_tests_for_python_module(tmp_path):
    package = tmp_path / "src" / "demo"
    package.mkdir(parents=True)
    (package / "billing.py").write_text("def total():\n    return 1\n", encoding="utf-8")

    report = inspect_repository(tmp_path)

    issue_kinds = {issue.kind for issue in report.issues}
    assert "missing-tests" in issue_kinds
