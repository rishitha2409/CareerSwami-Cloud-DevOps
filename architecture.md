# Architecture Note

The Status Service is a small Python Flask web application.

## Components
- Flask application (`app.py`)
- Local dependency file (`dependency.txt`)
- Environment configuration (`APP_VERSION`, `HOST`, `PORT`, `DEPENDENCY_PATH`)

## Request flow
- `GET /health`: returns HTTP 200 with status `ok` and the configured version. It does not check the dependency.
- `GET /ready`: checks whether the configured dependency file exists for every request. It returns HTTP 200 when present and HTTP 503 when absent. A log line records the event, outcome and duration.
- `GET /`: shows the service version and whether the dependency is available.

## Important distinction
Health means the process is alive. Readiness means the service's dependency is available, so the service can do its job.
