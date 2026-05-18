# Demo module repaired by Hermes AutoRepo Maintainer.


def calculate_total(items, tax_rate):
    """Return subtotal plus tax for a list of numeric item prices."""
    subtotal = 0
    for item in items:
        subtotal += item
    return subtotal * (1 + tax_rate)


def normalize_task_title(title):
    """Normalize a task title for consistent issue tracking."""
    return title.strip().title()
