# Evidence Log

Fill this in only after running each test. Do not invent results.
# Evidence Log

| Test | Expected result | Actual result / screenshot filename |
|---|---|---|
| Open `/` | Human-readable status page | Passed — home-page.png |
| Open `/health` | HTTP 200; status ok; version shown | Passed — health-check.png |
| Open `/ready` with dependency file present | HTTP 200; ready true | Passed — readiness-check.png |
| Rename dependency file and open `/ready` | HTTP 503; ready false | Passed — readiness-failure.png |
| Open `/health` while dependency is missing | Still HTTP 200 | Passed — verified during failure test |
| Fresh virtual environment install | Install succeeds using pinned lock file | Passed — requirements-lock.txt |



## What this evidence proves
The Status Service runs successfully in a fresh virtual environment. The health endpoint confirms that the application is running. The readiness endpoint correctly detects whether the dependency file is available.

Not tested: Deployment to an external production server.