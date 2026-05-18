# Proof Checklist

Use these artifacts for the Xiaomi MiMo 100T grant submission.

## Screenshots to capture

1. Test passing:

```bash
cd /home/ubuntu/hermes-autorepo-maintainer-demo
PYTHONPATH=src:. python3 -m pytest tests -q
```

2. Report generation:

```bash
PYTHONPATH=src:. python3 -m autorepo.cli . --output proof/agent-run-report.md --tests-passed
```

3. Git diff / project history:

```bash
git diff --stat
git log --oneline --decorate -5
```

4. Generated proof report:

```bash
sed -n '1,220p' proof/agent-run-report.md
```

## Best proof link

Upload this folder as a GitHub repository named:

`hermes-autorepo-maintainer-demo`

Then submit the GitHub link in the proof field.
