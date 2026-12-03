# Operator preflight for the shared task

Run this before telling participants the shared task is ready. Record observed
states; do not infer readiness from a successful page load.

## Service checks

| Component | Check | Status / note |
|---|---|---|
| Workbench and API | Sign in with a test account and open the session pages | |
| Database-backed application state | Check operator health/status; don't expose SQL access to attendees | |
| Tools | Confirm `chatqec-qec-tools` and `threshold-sweep` are admitted | |
| Composer | Confirm `chatqec-threshold-sweep` and its version are visible | |
| Worker/runtime | Verify the selected development worker and runtime are ready | |
| ChatQEC Assistant | Confirm the Assistant status and cited answer path | |
| Knowledge | Confirm Knowledge search returns source records | |
| Data | Stage `data/design-manifest.csv` through the approved Data mechanism, if supported; verify it appears to a participant | |
| Runs/Artifacts | Prepare one successful completed fallback run and verify both typed artifacts exist | |
| Python | Run the shared service or run-inspection example from a test client | |
| CLI | Build the `eqo-client` wheel from `dev-local` with `python tools/build_eqo_client.py`, which prints the SHA-256 to send with it. Install it by following the [installation guide](../examples/INSTALL.md) and confirm `eqo --version` shows `eqo-client`; then check `eqo remote status training`, workflow list, and run list from the intended OS clients | |

If Data upload is not supported or not configured, don't bypass the interface.
Mark the Data surface unavailable and use the repository copy as the shared
design document. Record that limitation as a finding.

## Safety gate

- Confirm the selected execution path is simulation/development only and cannot
  dispatch hardware or facility-scheduler work.
- Confirm the workflow's published ID/version and fixed parameters match the
  task manifest.
- If the worker/runtime is not ready, do not submit. Use the prepared completed
  run or explicitly report that no empirical result was available.
- Restrict the exercise to one new run at most. Participants must not change
  workflow parameters, publish a workflow, or run direct project tools from
  their notebooks.
- Confirm each participant has an individual account and the CLI/Python
  package, CA, and auth path work on the target OS. Never ask participants to
  share passwords or paste them into reports.
- Verify that read-only CLI/Python calls can inspect only data the test account
  is authorized to see. Keep the clients read-only.

## Fallback package

Keep these available in the training repository:

- `data/design-manifest.csv` — preregistered workflow conditions (not results).
- A prepared successful run ID and its result/plot artifacts (share only via
  the approved EQO account path).
- The Workbench section guide and the completed-run instructions in the
  facilitator guide.

Do not copy private run artifacts, internal host details, or credentials into
this public training repository.
