# Xiaomi MiMo 100T Grant Form Draft

## Project name

Hermes AutoRepo Maintainer

## Agent tools

Hermes Agent, Codex, Claude Code, Cursor, OpenCode

## Model series

Claude, GPT, DeepSeek, Gemini

## Work description

I built Hermes AutoRepo Maintainer, an autonomous codebase maintenance workflow running on my AWS VPS with Hermes Agent. The workflow inspects a repository, detects maintainability issues and simple bug patterns, suggests targeted repairs, runs regression tests, and generates a markdown verification report that can be attached to pull requests or review submissions.

The demo repository includes a small Python project with intentionally failing behavior. The agent workflow first reproduced the defects with tests: a calculator function returned only the tax amount instead of subtotal plus tax, and a task title normalizer failed to trim and title-case input. After the failing tests confirmed the issue, the code was repaired and the full test suite passed. The workflow then generated a proof report summarizing scan results, repair suggestions, and verification status.

The core pipeline is: repository scan → issue classification → repair planning → patch application → regression test execution → markdown report generation. I use this pattern to speed up debugging, refactoring, and maintenance across small automation and AI tooling projects. It reduces repetitive manual review work and creates a consistent evidence trail: terminal logs, test output, git diff, and generated reports.

This project is intentionally lightweight but production-oriented. It shows how coding agents can be used as repeatable development infrastructure, not just chat assistants. The next steps are to parse real CI failures, generate patch files automatically, comment on GitHub pull requests, and track repository health over time.

## Proof URL suggestions

Attach one or more of these after uploading the repo to GitHub:

- GitHub repository link
- Screenshot of `PYTHONPATH=src:. python3 -m pytest tests -q`
- Screenshot of `PYTHONPATH=src:. python3 -m autorepo.cli . --output proof/agent-run-report.md --tests-passed`
- Screenshot or link to `proof/agent-run-report.md`
- Screenshot of `git diff` showing the repaired demo bug

## Short version

Hermes AutoRepo Maintainer is an autonomous codebase maintenance workflow using Hermes Agent on an AWS VPS. It scans repositories, detects issues, suggests repairs, runs tests, and generates verification reports. I built a Python demo with failing behavior, reproduced the bugs through tests, repaired them, verified the full test suite, and generated a proof report for review.
