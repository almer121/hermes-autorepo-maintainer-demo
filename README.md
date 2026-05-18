# Hermes AutoRepo Maintainer Demo

Autonomous codebase maintenance workflow demo for agent-driven repository inspection, repair suggestions, test verification, and markdown reporting.

This project was built as proof for an AI builder grant application. It demonstrates a practical coding-agent workflow running on a Linux/AWS environment:

1. Scan a repository for maintainability signals.
2. Detect action markers, missing tests, and known bug patterns.
3. Suggest targeted repairs with confidence levels.
4. Run regression tests to verify the repair.
5. Generate a reviewer-friendly markdown report.

## Why this matters

Small teams often lose time on repetitive repository maintenance: finding stale TODOs, tracing simple defects, checking test coverage, and documenting what changed. Hermes AutoRepo Maintainer turns that into a repeatable agent workflow that can be run from a terminal and attached to pull requests or grant-review proof.

## Demo workflow

The included `demo_project/buggy_calculator.py` originally had two defects:

- `calculate_total([100, 50], 0.10)` returned only the tax amount (`15.0`) instead of subtotal plus tax (`165`).
- `normalize_task_title("  fix failing tests ")` returned lower-case text with whitespace instead of a normalized title.

The tests first reproduced the defects, then the code was repaired and verified.

## Project structure

```text
src/autorepo/inspector.py     repository scanner
src/autorepo/repair.py        repair suggestion engine
src/autorepo/report.py        markdown report renderer
src/autorepo/cli.py           command-line workflow
demo_project/                 sample target project
tests/                        regression tests
proof/agent-run-report.md     generated proof report
proof/xiaomi-form-draft.md    form response draft
```

## Run locally

```bash
PYTHONPATH=src:. python3 -m pytest tests -q
PYTHONPATH=src:. python3 -m autorepo.cli . --output proof/agent-run-report.md --tests-passed
```

Expected test result:

```text
.......                                                                  [100%]
```

## CLI example

```bash
PYTHONPATH=src:. python3 -m autorepo.cli . --output proof/agent-run-report.md --tests-passed
```

Example output:

```text
Report written: proof/agent-run-report.md
Issues detected: 0
Repairs suggested: 0
```

## Grant application positioning

Use this as a concrete proof of an autonomous codebase maintenance agent:

- Agent tool: Hermes Agent
- Supporting tools: Codex, Claude Code, Cursor, OpenCode if applicable
- Model series: Claude, GPT, DeepSeek, Gemini
- Proof: test output, generated report, repository link, and terminal screenshots

## Future roadmap

- Parse real test failure output and map stack traces to files.
- Generate patch files automatically.
- Add GitHub pull request comments.
- Score repository health over time.
- Integrate with CI to run after every push.
