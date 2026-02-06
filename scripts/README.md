# Smoke testing

Run quick local checks without relying on the test suite.

## Make executable (one-time)

- `chmod +x scripts/smoke.sh`

## Run all smoke tests

- `./scripts/smoke.sh --all`

## Show JSON output

By default the smoke script suppresses JSON output and only prints OK/FAIL.

- `./scripts/smoke.sh --api --show-output`
- `./scripts/smoke.sh --all --show-output`

## Run only API test

- `./scripts/smoke.sh --api`

Notes:

- The script never prints your token.
- If `EVENTBRITE_TOKEN` is already set in your shell, it will reuse it; otherwise it prompts (hidden input).
- The default python is `.venv/bin/python` if present.
- If you run commands manually, prefer `./.venv/bin/python` over `python` to ensure dependencies are installed.
