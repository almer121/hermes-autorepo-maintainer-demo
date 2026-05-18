from demo_project.buggy_calculator import calculate_total, normalize_task_title


def test_calculate_total_adds_tax_to_subtotal():
    assert calculate_total([100, 50], 0.10) == 165


def test_normalize_task_title_trims_and_title_cases_text():
    assert normalize_task_title("  fix failing tests ") == "Fix Failing Tests"
