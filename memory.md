# Session Memory Update (2026-03-03)

## Completed
- Fixed packaging backend for editable installs:
  - `pyproject.toml`: `build-backend = "setuptools.build_meta"`
- Stabilized service tests:
  - `tests_service/conftest.py` now uses shared in-memory SQLite
  - Uses `sqlite+pysqlite:///:memory:` + `StaticPool`
  - Removed per-test DB file deletion logic
- Added shell-compat guard for OpenClaw completion:
  - `~/.openclaw/completions/openclaw.zsh`
  - Wrapped `compdef` call with function-existence check
- Created local venv and installed project deps:
  - `.venv` with `.[web,dev]`

## Verification
- `./.venv/bin/pytest -q` => `252 passed` (full suite green)
- `./.venv/bin/pytest -q tests_service` => `28 passed`

## Team Runtime Status
- `omx team` still reproduces startup dispatch issue in this environment:
  - `worker_notify_failed:worker-1` in normal startup path
  - With `OMX_TEAM_SKIP_READY_WAIT=1`, team can start but workers become dead quickly and tasks remain pending
- `omx` auto-updated to `v0.7.6` during debugging, issue still reproducible

## Current Blocker
- Team worker lifecycle/dispatch remains unstable in non-interactive automation context
- Root path under investigation: `oh-my-codex/dist/team/runtime.js` + `tmux-session.js` dispatch/notify flow

## Next Suggested Actions
1. Add temporary debug logging around `dispatchCriticalInboxInstruction` outcomes (reason + transport)
2. Force `transport_direct` startup dispatch (bypass hook receipt wait) for first inbox notify
3. Re-verify `omx team` in an attached tmux client (not detached session)
