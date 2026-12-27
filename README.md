# CareerSwami Project 1 — Reproducible Status Service

## What this project does
A small Python Flask service with three endpoints:
- `/health`: confirms the process is running and returns the app version.
- `/ready`: checks whether the dependency file exists on every request.
- `/`: displays a human-readable status page.

The simulated dependency is the local file named by `DEPENDENCY_PATH`.

## Requirements
- Python 3.10 or newer
- pip
- A terminal (Windows PowerShell is fine)

## Run locally on Windows
1. Open PowerShell in this project folder.
2. Create a virtual environment:
   `py -m venv .venv`
3. Activate it:
   `.\.venv\Scripts\Activate.ps1`
   If PowerShell blocks activation, use Command Prompt and run:
   `.venv\Scripts\activate.bat`
4. Install the pinned dependency:
   `py -m pip install -r requirements.txt`
5. Set configuration for this terminal:
   `$env:APP_VERSION="1.0.0"`
   `$env:HOST="127.0.0.1"`
   `$env:PORT="5000"`
   `$env:DEPENDENCY_PATH="dependency.txt"`
6. Start the service:
   `py app.py`
7. Open a browser and visit:
   - http://127.0.0.1:5000/
   - http://127.0.0.1:5000/health
   - http://127.0.0.1:5000/ready

## Test readiness
Keep the server running. Open a second PowerShell window in the project folder.
- With `dependency.txt` present, open `http://127.0.0.1:5000/ready`. Expected: HTTP 200 and `{"ready":true,"dependency":"ok"}`.
- Rename `dependency.txt` to `dependency.off`. Open the same URL again. Expected: HTTP 503 and `{"ready":false,"dependency":"unreachable"}`.
- Open `/health` in both cases. It should remain HTTP 200.
- Rename `dependency.off` back to `dependency.txt` when finished.

## Reproducible install / lock
`requirements.txt` pins Flask to an exact version. After installation, record the complete resolved environment:
`py -m pip freeze > requirements-lock.txt`
Commit both `requirements.txt` and `requirements-lock.txt`.

## Clean-start evidence
Do not claim a clean start unless you actually test from a fresh folder or fresh virtual environment. Record:
- commands used to create the environment and install the lock file
- terminal output showing the service started
- `/health` response
- `/ready` response while the dependency exists
- `/ready` response after the dependency file is renamed
- `/health` response while the dependency is missing

## Rollback procedure
Keep the previous working project version in Git. If version 1.1.0 fails, identify the last known-good commit/tag (for example, `v1.0.0`) and restore it with:
`git checkout v1.0.0`
For normal continued work, create a new branch from that known-good version rather than overwriting history.

## Architecture note
This service is a single Flask process. It depends on one local file. `/health` checks only that the service responds; `/ready` checks the dependency file on every request. Configuration is read from environment variables and has documented defaults. Logs record readiness event, outcome and duration, without logging the file path or request body.

## Evidence checklist
- [ ] Screenshot of `/`
- [ ] Screenshot of `/health`
- [ ] Screenshot of `/ready` when dependency exists
- [ ] Screenshot of `/ready` when dependency is missing (HTTP 503)
- [ ] Screenshot of `/health` while dependency is missing (still HTTP 200)
- [ ] Terminal screenshot of clean environment setup and install
- [ ] `requirements-lock.txt` committed
- [ ] README and architecture explanation reviewed
- [ ] Rollback procedure documented
