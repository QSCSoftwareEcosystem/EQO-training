# EQO training dry run — December 4, 2026

**Time:** Friday, December 4, 10:00 a.m.–12:00 p.m. America/New_York (ET)

**Host:** EQO Workbench

**Format:** Facilitated walkthrough with participant exercises

## Session outcomes

By noon, participants should be able to:

1. Sign in and identify the EQO deployment and services available to them.
2. Find a published capability and understand its inputs, outputs, and limits.
3. Build or select a compatible workflow in Composer and check readiness.
4. Follow a run and find its output artifacts and provenance.
5. Recognize when a service or workflow is blocked and know what to do next.

The dry run tests the hosted user experience. It does not authorize hardware or
facility-scheduler work. A result marked simulated is not hardware evidence.

## Agenda at a glance

| Time | Activity | Participant action | Evidence / outcome |
|---|---|---|---|
| 10:00–10:08 | Welcome and scope | Hear the goals and execution boundaries | Shared understanding of what this dry run does and does not exercise |
| 10:08–10:20 | Sign in and orient | Open the Workbench; locate Overview, Tools, Data, Knowledge, Assistant, Compose, Runs, and Artifacts | Access issues and visible service states recorded |
| 10:20–10:35 | Service discovery exercise | Find OpenQEvo and inspect its published capability and guidance | Participants distinguish catalog presence from execution readiness |
| 10:35–10:50 | Composer exercise | Start from a circuit intent or guided workflow; inspect the typed inputs, handoffs, and outputs | A valid workflow plan and its readiness state |
| 10:50–11:00 | Preflight and go/no-go | Review the operator’s worker, runtime, storage, and workflow snapshot | Decide whether to submit a fresh run or use the completed-run fallback |
| 11:00–11:25 | Guided scientific example | Use the prepared small two-qubit Hamiltonian for OpenQEvo Trotter synthesis, if preflight passes | A run record, attributed OpenQASM circuit, and synthesis provenance report; otherwise use a completed example |
| 11:25–11:40 | Results and provenance exercise | Find the run, inspect its state, open artifacts, and identify workflow/runtime provenance | Participants can explain what the result shows and what it does not show |
| 11:40–11:50 | Optional service sampler | Try a service that the operator has confirmed is enabled; otherwise inspect its status and limits | Optional service feedback, with unavailable services recorded accurately |
| 11:50–11:57 | Recovery scenario and feedback | Respond to a blocked workflow or unavailable service; share one confusing step | Safe response practiced and usability issues captured |
| 11:57–12:00 | Close | Review findings, owners, and readiness decisions | Follow-up actions assigned |

**Total: 120 minutes.**

## Facilitator guide and exercises

### 10:00–10:08 — Welcome and scope

- Explain that EQO coordinates admitted operations and records typed handoffs,
  run state, artifacts, and provenance.
- Set the dry-run boundary: no hardware jobs or facility scheduler submissions.
- Explain the difference between published, ready, blocked, and simulated.
- Ask participants to use their own accounts and not share passwords or tokens.

### 10:08–10:20 — Sign in and orient

Ask participants to:

1. Sign in through the approved Workbench URL.
2. Find **Overview** and identify the service status shown there.
3. Locate **Tools**, **Data**, **Knowledge**, **Assistant**, **Compose**,
   **Runs**, and **Artifacts**.
4. Report whether any area is missing, unavailable, or unclear.

The operator records failures and account-scope issues without asking anyone
to disclose credentials. Explain that a page loading successfully does not by
itself prove that a worker, runtime, or artifact store is ready.

### 10:20–10:35 — Service discovery exercise

In **Tools**, participants find **OpenQEvo** and answer:

- What operation is published for the Trotter synthesis example?
- What typed input does it expect?
- What output artifact should it produce?
- Which method or runtime limitations are documented?
- Does the catalog say it is ready to run in this deployment?

The facilitator reinforces that a catalog entry is not an execution guarantee.
Use only the published OpenQEvo Trotter workflow; do not substitute the stale
multi-tool Evolution Readiness path.

### 10:35–10:50 — Composer exercise

In **Compose**, participants inspect the approved guided workflow or begin from
the circuit-intent path if it is available in the hosted version:

```text
Circuit input → Simulate → Analyze results → Results
```

For the scientific example, trace the OpenQEvo path from its Pauli-Hamiltonian
input to its OpenQASM circuit output. Ask participants to identify:

- Required inputs and their types.
- How the output of one operation becomes the next operation's input.
- Which workflow version is selected.
- The current preflight/readiness message and what it means.

Do not publish a participant-created workflow during this exercise. If the
hosted Composer does not offer the circuit-intent path, use the already
published guided workflow and record the difference for follow-up.

### 10:50–11:00 — Preflight and go/no-go

The operator gives a short status for the Workbench/API, storage, worker,
compatible runtime, and selected workflow. Participants find the readiness
message for the planned example.

- **Go:** all required preflight checks pass and a fresh bounded dry-run is
  approved; submit one run in the next activity.
- **Fallback:** any required check is blocked, unclear, or degraded; do not
  submit. Use a prepared completed run and record the blocker.

The operator—not participants—handles service recovery. Do not bypass an
admission or readiness gate to keep the exercise moving.

### 11:00–11:25 — Guided scientific example

Use the small, prepared two-qubit Hamiltonian with **OpenQEvo Trotter
synthesis**. Before submission, confirm the workflow version, input, target,
worker/runtime readiness, and that the example cannot dispatch hardware or
facility work.

If approved and ready, submit one run through the Workbench. Ask participants
to observe the visible state changes and note the run identifier. If execution
is not ready or takes too long, open the completed fallback run instead.

Expected evidence, when present:

- An OpenQASM circuit artifact.
- A synthesis provenance report with the selected method and parameters.
- Workflow version and runtime/source identity.
- Circuit depth and gate counts, if reported by the workflow.

Do not claim scientific validation or hardware performance based only on a
successful dry-run result.

### 11:25–11:40 — Results and provenance exercise

Participants use **Runs** and **Artifacts** to answer:

1. Is the run ready, running, completed, failed, blocked, or simulated?
2. Which workflow version produced it?
3. Where are the circuit and provenance report?
4. What input and method information can be traced?
5. What can this run establish, and what would require separate evidence?

The target answer is that EQO preserves the execution record and declared
artifacts; a local or simulated example does not establish hardware execution
or facility acceptance.

### 11:40–11:50 — Optional service sampler

Select at most one optional service that the operator has confirmed is
available in this deployment. Suggested choices:

- **Assistant:** ask a QEC concept question and inspect whether the answer
  includes citations. If unavailable or degraded, show its status and continue.
- **Data or Knowledge:** locate a record or resource relevant to the example;
  distinguish informational records from executable workflow inputs.
- **CLI/Python:** use the [read-only examples](examples/) only if the remote
  endpoint, installation, and per-user authentication have passed their
  separate preflight checks. The examples cover status and discovery; they do
  not submit workflows. Do not put credentials in shell history or notebook
  cells.

If none is confirmed available, use this time to inspect status messaging and
capture what participants expected to find.

### 11:50–11:57 — Recovery scenario and feedback

Present a blocked-worker or unavailable-service message. Ask participants what
they would do. The expected response is to stop before submission, capture the
user-visible message, and contact the named operator/support contact. Users
should not restart services or bypass readiness checks.

Capture quick feedback:

- Which instruction or status message was unclear?
- Could you tell whether it was safe to submit?
- Could you find the run and its artifacts without help?
- Which service or example should be added to the next session?

### 11:57–12:00 — Close

Review access, workflow, service, and training-documentation issues. Assign an
owner and due date to each blocker. Decide separately whether the Workbench,
CLI, and Python tracks are ready for the first live training.

## Preparation checklist

- Confirm the approved URL, account access, support contact, and sign-out path.
- Confirm Workbench/API, storage, worker, runtime, workflow, and artifact
  readiness using the operator runbook.
- Prepare the small two-qubit Hamiltonian and a completed fallback run with
  circuit and provenance artifacts.
- Confirm the selected example cannot submit hardware or facility work.
- Confirm any optional service before including it in the live exercise.
- Keep remote CLI/Python out of the participant path unless their separate
  acceptance checks pass.
- Pre-open the Workbench and hide credentials, private account details,
  internal logs, and unrelated browser tabs.

## Go/no-go summary

The Workbench exercise can proceed when participant access, the selected
workflow, readiness messaging, and a safe completed-run fallback are confirmed.
Submitting a fresh run requires all execution preflight checks to pass. Treat
Assistant, CLI, and Python as separate optional service tracks and report each
as ready, blocked, degraded, or not evaluated based on observed evidence.
