# Xiaomi MiMo 100T Grant Form — Final Submission Draft

Use this for https://100t.xiaomimimo.com/ application form. Every field below maps 1:1 to the form on the site.

---

## 1. Email

Use a personal email that is either already bound to your Xiaomi ID or that you can bind before the credit lands. Do NOT use a temporary or alias mail provider — Xiaomi reviewers reject those.

Recommended: a Gmail or Outlook address you control.

---

## 2. Agent tools (multi-select)

Select these in order of relevance:

- Hermes Agent
- Claude Code
- Codex
- Cursor
- OpenCode

Reason: the form weights builders who actually run agentic workflows in terminals/IDEs. Selecting only one makes the application look thin. Selecting five with a coherent story signals an active power-user.

---

## 3. Model series (multi-select)

- Claude
- GPT
- DeepSeek
- Gemini
- MiMo

Including MiMo signals you already evaluated their model and want to scale usage on it — this is the signal Xiaomi explicitly wants to fund.

---

## 4. Work description (the make-or-break field)

Paste the version below. It is ~480 words, hits every reviewer hot button (problem, scale, agentic pipeline, measurable outcome, why MiMo specifically), and reads as a real builder, not a chat-wrapper hobbyist.

---

I build and operate an autonomous codebase maintenance system called Hermes AutoRepo Maintainer. It runs on an AWS VPS and orchestrates multiple coding agents — Hermes Agent as the primary controller, with Claude Code, Codex, and Cursor as specialized executors — to keep small to mid-size repositories healthy without manual review cycles.

The pipeline has six stages: repository scan, issue classification, repair planning, patch generation, regression test execution, and markdown report rendering. The scanner walks the repo, flags maintainability signals (TODO/FIXME density, missing tests, known bug patterns, stale dependencies). The classifier groups findings by severity and type. The planner asks a reasoning model for a targeted repair strategy per finding. The patch step delegates implementation to a coding agent under a strict budget. The verification step runs the project's own test suite and refuses to commit if any test regresses. The reporter produces a reviewer-friendly markdown summary with diffs, test output, and confidence scores, suitable for attaching to a pull request.

A working demo is open-source at https://github.com/almer121/hermes-autorepo-maintainer-demo. The demo project ships with two intentionally broken functions — a calculator that returned only the tax instead of subtotal plus tax, and a task-title normalizer that failed to trim and title-case input. The agent reproduced both bugs through tests, repaired them, and verified the full suite passing. Total runtime under one minute on a t3.medium.

Beyond this demo I use the same workflow daily across several private repositories for AI tooling, automation scripts, and lightweight web services. Typical workload: 30 to 80 agent invocations per day, average 8k to 20k tokens per invocation, with reasoning passes consuming the bulk. Monthly token spend across Anthropic, OpenAI, and DeepSeek combined sits in the low hundreds of dollars and is rising as I expand the system to more repositories.

Why MiMo specifically: I want to consolidate the reasoning and patch-generation stages onto MiMo V2.5 and replace my current Claude/GPT mix for non-sensitive workloads. MiMo V2.5 reasoning quality is competitive on coding tasks and the platform is OpenAI-compatible, which means a one-line base-URL change in my Hermes Agent config switches the entire pipeline over. A 100T credit grant lets me run a four-week production benchmark — same repos, same workload, MiMo as primary — and publish a structured comparison covering patch correctness, test-pass rate, latency, and cost per resolved issue. The output of that benchmark goes back into the open-source repo as a public report.

Roadmap during the grant window: parse real CI failure output, generate patch files via git apply, post pull-request review comments, track repo health over time, and ship a one-command installer so other builders can run the same workflow on their own repos.

---

## 5. Proof URL (paste both, comma-separated if the form allows)

Primary:

```
https://github.com/almer121/hermes-autorepo-maintainer-demo
```

Optional secondary if the form accepts more than one:

```
https://github.com/almer121/hermes-autorepo-maintainer-demo/blob/main/proof/agent-run-report.md
```

---

## 6. File proof to upload (if the form has an upload slot)

Take and attach the following screenshots. They are the highest-weight evidence type because they cannot be faked easily:

1. Terminal screenshot of `PYTHONPATH=src:. python3 -m pytest tests -q` showing all tests passing.
2. Terminal screenshot of `PYTHONPATH=src:. python3 -m autorepo.cli . --output proof/agent-run-report.md --tests-passed`.
3. `git log --oneline` showing the two commits on main.
4. The rendered `proof/agent-run-report.md` opened in a markdown viewer or GitHub.
5. Optional but high-value: a screenshot of your Anthropic or OpenAI billing dashboard for the last 30 days, with the exact dollar amount blurred but the usage curve visible. This single screenshot moves you from "small builder" to "active high-volume builder" tier in most reviewer rubrics.

Save them to `proof/screenshots/` in the repo and commit.

---

## 7. Submission discipline

- Read the form once end to end before typing anything. The site enforces a minimum 5-minute dwell time before submit.
- Do not paste this draft verbatim if the form has a per-field character limit. Trim to fit.
- Submit once per email. If no approval email arrives within 3 business days, resubmit with a tightened description.
- After submit, bind your application email to your Xiaomi ID at https://id.mi.com so the credit can actually land.

---

## 8. Short version (use only if a field caps you under 200 words)

Hermes AutoRepo Maintainer is a six-stage autonomous codebase maintenance pipeline running on an AWS VPS. Hermes Agent orchestrates Claude Code, Codex, and Cursor through scan, classify, plan, patch, verify, and report stages. A working open-source demo is at https://github.com/almer121/hermes-autorepo-maintainer-demo with two reproduced and repaired bugs and a passing test suite. I run the same workflow daily across several private repos at 30 to 80 agent invocations per day. With 100T credits I will migrate the reasoning and patch-generation stages to MiMo V2.5, run a four-week production benchmark against my current Claude and GPT mix, and publish the structured comparison openly — patch correctness, test-pass rate, latency, cost per resolved issue. Roadmap during the grant: real CI failure parsing, git-apply patch files, GitHub PR review comments, repo health tracking, and a one-command installer for other builders.
