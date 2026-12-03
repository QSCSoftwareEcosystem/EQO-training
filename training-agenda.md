# EQO training agenda — four-hour session

**Duration:** 4 hours, including breaks and setup time

**Audience:** Researchers and developers learning to use EQO

**Format:** Facilitated walkthrough followed by guided participant practice

This is the full participant training agenda. The separate
[two-hour dry-run agenda](agenda.md) is for evaluators and developers testing
the materials and hosted workflow before this session. Set the date, time,
delivery mode, and access details for each actual training cohort before
circulating this agenda.

## Learning outcomes

By the end of the session, participants should be able to:

1. Sign in and orient themselves in the EQO Workbench.
2. Find published capabilities and distinguish publication from readiness.
3. Inspect a workflow's typed inputs, outputs, version, and execution limits.
4. Check readiness and explain when to proceed, wait, or ask an operator.
5. Follow a run and inspect its artifacts and provenance.
6. Use the remote Python client or CLI for read-only discovery when access has
   been approved and configured.
7. Explain what the observed result supports and what it does not establish.

## Agenda at a glance

| Elapsed time | Duration | Activity | Participant outcome |
|---|---:|---|---|
| 0:00–0:15 | 15 min | Welcome, goals, and execution boundaries | Know the session goals, support contact, and hardware/scheduler limits |
| 0:15–0:35 | 20 min | Sign in and Workbench orientation | Locate Overview, Tools, Knowledge, Assistant, Compose, Data, Runs, and Artifacts |
| 0:35–0:55 | 20 min | EQO concepts and service discovery | Distinguish capabilities, workflows, services, workers, and readiness |
| 0:55–1:15 | 20 min | Frame the scientific question | State a testable question and identify what evidence would answer it |
| 1:15–1:25 | 10 min | Break | — |
| 1:25–1:55 | 30 min | Inspect the experiment and workflow | Trace the published operation, version, typed handoffs, outputs, and limits |
| 1:55–2:15 | 20 min | Readiness and safe execution | Interpret preflight status and the go/no-go decision |
| 2:15–2:40 | 25 min | Guided run or prepared-run walkthrough | Follow a bounded run, or inspect the prepared fallback if blocked |
| 2:40–2:50 | 10 min | Break | — |
| 2:50–3:15 | 25 min | Inspect results, artifacts, and provenance | Connect run state and artifact evidence to workflow/runtime provenance |
| 3:15–3:35 | 20 min | Remote client lab: CLI and Python | Complete read-only discovery with an installed client, if approved |
| 3:35–3:50 | 15 min | Interpret evidence and limitations | Separate supported observations from unsupported scientific claims |
| 3:50–4:00 | 10 min | Recovery, feedback, and next steps | Know how to respond to blocked states and where to get help |

**Total: 4 hours.**

## Facilitator notes

### Welcome and boundaries

- Explain that EQO coordinates admitted operations and records typed inputs,
  run state, outputs, and provenance.
- State which actions are permitted in the training environment. Do not submit
  hardware or facility-scheduler work unless that use has been separately
  authorized and prepared.
- Explain the difference between published, ready, blocked, simulated, and
  completed states.

### Workbench orientation and discovery

- Have each participant sign in with their own account.
- Visit the main Workbench areas and note which services are available.
- In Tools, find the selected training capability. Discuss why catalog presence
  alone does not show that a compatible worker/runtime is ready.
- Use Knowledge and Assistant only if the operator has confirmed they are
  available for the session.

### Scientific question and workflow inspection

- Use the shared threshold-evidence task or choose a bounded task appropriate
  to the cohort.
- Ask participants to write down an initial expectation before inspecting the
  result.
- Inspect the workflow version, required input types, artifact handoffs,
  expected outputs, execution target, and documented limitations.
- Compare the experiment design with the actual run artifact. A design manifest
  describes planned conditions; it is not measured data.

### Readiness and guided execution

- The operator reviews the deployment, worker, runtime, storage, and workflow
  preflight before any run.
- Submit at most one bounded run, and only if every required gate passes and
  the action has been approved for the training environment.
- Otherwise use the prepared completed run or a design-only exercise. Never
  bypass a gate to keep the agenda moving.

### Results and provenance

- Have participants find the run in Runs and inspect its state.
- Open the output artifact and identify its type, contents, and provenance.
- Ask what evidence the run provides and what requires more samples, a separate
  validation, hardware evidence, or facility acceptance.

### Remote client lab

- Make this lab conditional on an approved package source/version, successful
  participant installation, approved HTTPS endpoint and CA setup, and verified
  per-user authentication, authorization, and audit behavior.
- Follow the [installation guide](examples/INSTALL.md) before the session.
- Start with read-only status and discovery using the
  [CLI walkthrough](examples/cli/README.md) or
  [Python examples](examples/python/README.md).
- If any preflight item is missing, use the Workbench and show the client path
  as an operator demonstration only. Do not put credentials in commands,
  notebooks, or shared notes.

## Preparation

- Choose the cohort's scientific example and verify its published workflow
  version and limitations.
- Complete the operator preflight and prepare a completed-run fallback.
- Send participants the Workbench URL, account instructions, support contact,
  and any approved client installation package through designated channels.
- If offering the client lab, participants should install and verify the client
  before the session; do not spend training time troubleshooting local Python
  environments beyond the planned support window.
- Prepare a shared evidence worksheet and a way to capture questions and
  follow-up actions.
