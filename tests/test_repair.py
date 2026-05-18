from autorepo.repair import suggest_repairs
from autorepo.inspector import Issue, RepositoryReport
from pathlib import Path


def test_repair_suggests_actionable_patch_for_tax_bug():
    report = RepositoryReport(
        root=Path("/repo"),
        total_files=1,
        python_files=1,
        todo_markers=0,
        issues=[
            Issue(
                kind="failing-test-pattern",
                path=Path("demo_project/buggy_calculator.py"),
                line=8,
                message="calculate_total returns only tax amount instead of subtotal plus tax",
            )
        ],
    )

    repairs = suggest_repairs(report)

    assert len(repairs) == 1
    assert repairs[0].path == Path("demo_project/buggy_calculator.py")
    assert "subtotal * (1 + tax_rate)" in repairs[0].suggested_change
    assert repairs[0].confidence == "high"
