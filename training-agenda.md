# EQO training agenda — four-hour session

**Duration:** 4 hours, including breaks and setup time

**Audience:** Researchers and developers learning to use EQO

**Format:** Facilitated walkthrough followed by guided participant practice

This is the full participant training agenda. The separate
[two-hour dry-run agenda](agenda.md) is for evaluators and developers testing
the materials and hosted workflow before this session. Set the date, time,
delivery mode, and access details for each actual training cohort before
circulating this agenda.

The block lengths are provisional. They will be adjusted using the timing log
and findings from the December 4 dry run.

## Learning outcomes

By the end of the session, participants should be able to:

1. Sign in and orient themselves in the EQO Workbench.
2. Find published capabilities and distinguish publication from readiness.
3. Frame a testable scientific question and say what evidence would answer it.
4. Inspect a workflow's typed inputs, outputs, version, and execution limits.
5. Check readiness and explain when to proceed, wait, or ask an operator.
6. Follow a run and inspect its artifacts and provenance.
7. Use the remote Python client or CLI for read-only discovery when access has
   been approved and configured.
8. Explain what the observed result supports and what it does not establish.

## Agenda at a glance

{% include training-agenda-table.md %}

## Facilitator notes

### Welcome and boundaries

- Explain that EQO coordinates admitted operations and records typed inputs,
  run state, outputs, and provenance.
- State which actions are permitted in the training environment. Do not submit
  hardware or facility-scheduler work unless that use has been separately
  authorized and prepared.
- Explain the difference between published, ready, blocked, simulated, and
  completed states.
- Ask the opening question as a poll and note the result. You ask it again
  when interpreting the evidence.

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
- By default the operator submits at most one bounded run on screen, and only
  if every required gate passes and the action has been approved for the
  training environment. Let each participant submit their own run only if the
  dry run showed the platform has the capacity.
- Otherwise use the prepared completed run or a design-only exercise. Never
  bypass a gate to keep the agenda moving.

### Results and provenance

- Have participants find the run in Runs and inspect its state.
- Open the output artifact and identify its type, contents, and provenance.
- Ask what evidence the run provides and what requires more samples, a separate
  validation, hardware evidence, or facility acceptance.

### Interpreting evidence

- Don't shorten this block; it is the point of the session. Use the buffer
  if earlier blocks ran over.
- Ask each participant for one claim the evidence supports, one it doesn't,
  and one next experiment.
- Ask the opening question again and compare the answers with the first poll.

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
