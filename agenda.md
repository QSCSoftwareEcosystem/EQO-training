# EQO training dry run — December 4, 2026

**Time:** Friday, December 4, 10:00 a.m.–12:00 p.m. America/New_York (ET)

**Host:** EQO Workbench

**Format:** Facilitated shared scientific task

## The shared task

Teams investigate one question using the same EQO environment and the same
evidence:

> A bounded repetition-code sweep compares distances 3 and 5 at two physical
> error rates. What can the observed data support, and is it enough to claim a
> threshold?

The task uses the published `chatqec-threshold-sweep` workflow only if its
version and preflight are confirmed in the hosted deployment. Its current
source definition uses 32 shots per condition and explicitly says the empirical
result is not an inferred threshold. Participants must analyze actual run
artifacts; no result values are assumed in advance.

The [shared-task packet](shared-task/) includes the participant brief,
facilitator guide, observation card, operator preflight, and a
[design manifest](shared-task/data/design-manifest.csv). The manifest records
conditions; it is not measured data.

## Session outcomes

By noon, participants should be able to:

1. Use ChatQEC and Knowledge to frame a scientific question and locate sources.
2. Find an admitted tool and inspect its published workflow and typed outputs.
3. Distinguish the task design manifest from measured results in Data and
   Artifacts.
4. Check readiness, inspect one run, and trace its provenance.
5. Explain which claims the observed sample supports and which it cannot
   establish.
6. Report missing services and blocked states without bypassing them.

This is a dry run. No hardware or facility-scheduler work is authorized.
Simulated results are not hardware evidence.

## Agenda at a glance

| Time | Activity | Participant action | Evidence / outcome |
|---|---|---|---|
| 10:00–10:08 | Welcome and boundaries | Hear the question, shared-task rules, and no-hardware limit | Teams know the task and safety boundary |
| 10:08–10:18 | EQO orientation | Check Overview; locate Tools, Data, Knowledge, Assistant, Compose, Runs, and Artifacts | Service availability and access gaps recorded |
| 10:18–10:28 | Form an expectation | Write an initial answer; ask ChatQEC and find one Knowledge source | Question, initial hypothesis, and source captured |
| 10:28–10:43 | Inspect the workflow | Find the admitted operation in Tools and inspect `chatqec-threshold-sweep` in Composer | ID/version, fixed conditions, output types, readiness captured |
| 10:43–10:53 | Preflight go/no-go | Review the operator's worker/runtime and confirm simulation-only route | Go with one approved run, or use the prepared fallback |
| 10:53–11:15 | Generate or select shared evidence | Operator submits at most one run if all gates pass; otherwise open the prepared run | One common run ID and empirical result artifact, or an explicit block |
| 11:15–11:30 | Inspect Data, Runs, and Artifacts | Compare the design manifest with observed rows; record actual sample counts | Completed evidence card with provenance |
| 11:30–11:42 | CLI/Python cross-check | Use read-only CLI or Python to find the same workflow/run if client access is ready | Client path checked on available OSes, or limitation recorded |
| 11:42–11:52 | Compare team conclusions | Share supported claim, unsupported claim, and next experiment | Discussion distinguishes evidence from threshold claims |
| 11:52–11:57 | Recovery and feedback | Review one blocked/unavailable service and report confusing UI | Recovery behavior and issues captured |
| 11:57–12:00 | Close | Summarize readiness and assign follow-up owners | Next steps recorded |

**Total: 120 minutes.**

## Facilitator notes

- The task should be collaborative, not a race. Everyone analyzes the same
  published workflow and same run artifact.
- Ask participants to write their expectation before looking at results.
- ChatQEC the Assistant and the admitted ChatQEC threshold-sweep tool are
  different surfaces. Test each status/use separately.
- The Data section may not be configured or support upload. If the operator
  cannot stage the design manifest through its supported path, record Data as
  unavailable and use the repository copy. Do not connect to SQL directly.
- Use the Workbench for ChatQEC questions and Composer interaction. Remote
  Basic Auth CLI/Python commands remain read-only.
- If a gate fails, the fallback is a prepared successful run or a design-only
  analysis. Do not invent results or bypass admission/readiness.

## Operator preparation

Complete the [operator preflight](shared-task/operator-preflight.md). Confirm
the exact workflow/version, optional ChatQEC and Knowledge availability, Data
path, client package/CA setup, and one safe completed fallback before the
session. Confirm the run cannot reach hardware or a facility scheduler.
