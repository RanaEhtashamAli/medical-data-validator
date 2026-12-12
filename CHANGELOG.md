# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

This file starts at 2.1.2. Earlier releases are described in their GitHub
release notes and commit history.

## [2.1.2] - 2026-12-12

### Security

- **The dashboard no longer serves the Werkzeug debugger to the network.**
  `run_dashboard()` called `app.run(host="0.0.0.0", port=5000, debug=True)`.
  Werkzeug's debug mode exposes an interactive console that executes
  arbitrary Python in the server process, and binding all interfaces made it
  reachable from anywhere that could route to port 5000.

  The defaults are now loopback with debugging off, overridable through
  `MEDVAL_DASHBOARD_HOST`, `MEDVAL_DASHBOARD_PORT` and
  `MEDVAL_DASHBOARD_DEBUG`. Asking for debug mode on a non-loopback address
  raises `RuntimeError` rather than quietly obliging; `run_production_server`
  carries the same guard.

  Anyone who ran `run_dashboard()` on a reachable host should treat that
  deployment as having had an unauthenticated remote code execution console.

### Fixed

- **Compliance plugin discovery returned nothing on Python 3.9 and 3.8.**
  `discover_plugins()` called `importlib.metadata.entry_points(group=...)`.
  The selectable form of that API arrived in 3.10; below it the call takes no
  arguments and returns a dict keyed by group, so passing `group` raised
  `TypeError` — which a blanket `except Exception: return plugins` caught and
  turned into an empty list, indistinguishable from "no plugins installed".

  So on every interpreter under 3.10, including the 3.8 floor this package
  declares, `fhir_r4` and `snomed_ct` were never registered,
  `/api/compliance/plugins` reported none, and the dashboard's plugin table
  was empty. Nothing was logged and nothing raised.

  The fallback is now in place, a failure that is *not* this API difference
  logs a warning instead of reporting "no plugins", and a plugin that fails to
  load leaves a debug record naming itself. Two regression tests pin the
  behaviour on every interpreter rather than only on old ones.

- **A plugin is registered once even when its entry point appears several
  times.** The pre-3.10 `entry_points()` does not deduplicate across
  `sys.path`, which an editable install arranges routinely; that made
  `/api/compliance/plugins` report six built-ins instead of two once
  discovery worked at all.

- `_update_job()` now rejects unknown column names instead of interpolating
  them into SQL, so a caller's typo fails loudly at the call site.

### Changed

- CI runs the 3.9 leg on `ubuntu-22.04`. `ubuntu-latest` has rolled to 26.04,
  which `setup-python` has no 3.9 build for, so that leg had never executed a
  single test. Everything under "Fixed" above was found the first time it ran.
- `reportlab` is capped below 5.1.0 for `python_version < "3.10"`. 5.1.0
  declares `requires_python ">=3.9,<4"` but raises
  `ImportError("reportlab requires Python 3.10+")` on import, so an uncapped
  range installed cleanly on 3.9 and then broke every import of this package.
- Two PEP 604 annotations (`ComplianceTemplate | None`, `str | None`) in
  module-level signatures became `typing.Optional`. Those are evaluated at
  import time, so they were a `TypeError` on 3.9.
- The package is Black- and isort-formatted, and `bandit -ll` reports nothing.
  The three findings it did report are annotated in place with the reasoning,
  on named constants so that reformatting cannot detach the marker from the
  line it applies to.

### Notes

- No change to validation logic, compliance scoring, report output or the
  public API. 908 tests pass on Python 3.9 and 3.11.
