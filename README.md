# Bench & Bolt · Group Customer Studio

[Review 4 record](https://ms543-create.github.io/is218-bench-and-bolt/#review-4) · [Portfolio presentation](https://ms543-create.github.io/career---portfolio/demo.html)

Local staff-intake prototype for the fictional repair shop. Momo approved this workflow on December 3; Codex wrote and tested the implementation. Solo-work confirmation and real peer review remain pending.

## Run locally

Use Python 3.14. In this repository:

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m flask --app app run --host 127.0.0.1 --port 4191
```

Open http://127.0.0.1:4191 on the same computer. Keep the terminal open. Use synthetic data only. This is a trusted local coordinator tool, not a publicly authenticated service. Do not expose it through a tunnel or bind it to a public interface. The app rejects non-loopback clients and unexpected host names, and protects changes with CSRF tokens.

Create Demo rider / city / Brake rub / Friday. Accept the request to hand it to repair staff, then mark it completed. The queue and detail read the same saved record. History records each transition; no real notification, booking or payment happens. Stop and restart the app to show persistence. Keep the ignored instance directory, which stores SQLite data and the session key.

## Checks

```powershell
.venv/Scripts/python.exe -m pytest -q
```

December 3: 9 tests passed. Browser rehearsal is pending after the embedded preview timed out. See tests/test_workflow.py and the project record for exact checks.

Edit PROJECT-RECORD.md as the single record; run `pwsh -File build-docs.ps1` to generate docs/index.html. GitHub Pages hosts documentation only, not the Flask app.
