# Agendas

There are two agendas:
[the two-hour dry run on December 4](#two-hour-dry-run--december-4-2026), and
[the four-hour training](#four-hour-training--date-to-be-decided) that follows
it.

## Two-hour dry run — December 4, 2026

**Time:** Friday, December 4, 10:00 a.m.–12:00 p.m. America/New_York (ET)

**Host:** EQO Workbench

**Audience:** the testing committee: training evaluators and developers. Each
person also carries out one of the [dry-run assignments](shared-task/dry-run.md).

**Format:** Online, facilitated shared scientific task. Participants work
individually from their own accounts and compare conclusions in a whole-group
debrief.

This session rehearses the core of the EQO training. The full training will
be longer and gets its own agenda, based on what the dry run finds.

### The shared task

Participants investigate one question using the same EQO environment and the
same evidence:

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

### Session outcomes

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

### Agenda at a glance

| Time | Activity | Participant action | Evidence / outcome |
|---|---|---|---|
| 10:00–10:05 | Welcome, boundaries, how to test | Hear the question and the no-hardware limit; answer the opening poll; testers hear how to take notes | Everyone knows the task, the safety boundary, and how to report |
| 10:05–10:15 | Sign in and EQO orientation | Sign in; check Overview; locate Tools, Data, Knowledge, Assistant, Compose, Runs, and Artifacts | Sign-in problems found early; service availability recorded |
| 10:15–10:25 | Form an expectation | Post an initial answer in the chat; ask ChatQEC and find one Knowledge source | Question, initial hypothesis, and source captured |
| 10:25–10:38 | Inspect the workflow | Find the admitted operation in Tools and inspect `chatqec-threshold-sweep` in Composer | ID/version, fixed conditions, output types, readiness captured |
| 10:38–10:55 | Go/no-go and shared evidence | Operator reports the preflight result, then submits at most one run on screen if all gates pass; by 10:53, switch to the prepared run if no result | One common run ID and empirical result artifact, or an explicit block |
| 10:55–11:13 | Inspect Data, Runs, and Artifacts | Open the same run; compare the design manifest with observed rows | Observed rows, sample counts, and provenance noted |
| 11:13–11:18 | CLI/Python demo | Operator shows read-only client commands; D2 testers try the client on their own and report in their findings | Client path shown, or limitation recorded |
| 11:18–11:33 | Compare conclusions | Post a supported claim, an unsupported claim, and a next experiment; repeat the opening poll | Shared evidence card; discussion separates evidence from threshold claims |
| 11:33–11:38 | Recovery | Review one blocked or unavailable service the group hit | Recovery behavior captured |
| 11:38–11:50 | Committee debrief | Discuss the training itself: what to keep, cut, or change for the real session | Top changes for the real training |
| 11:50–11:53 | Close | Summarize readiness, assign follow-up owners, remind testers to send findings | Next steps recorded |
| 11:53–12:00 | Buffer | Time held for sign-in or service delays | — |

**Total: 113 minutes of activities plus 7 minutes of buffer.**

### Facilitator notes

- Follow the [run sheet](shared-task/run-sheet.md) for each block's chat
  prompt, poll, and cutoff time.
- Ask a second person (the operator or a helper) to watch the chat and handle
  sign-in problems in private messages, so the group isn't held up.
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

### Operator preparation

Complete the [operator preflight](shared-task/operator-preflight.md). Confirm
the exact workflow/version, optional ChatQEC and Knowledge availability, Data
path, client package/CA setup, and one safe completed fallback before the
session. Confirm the run cannot reach hardware or a facility scheduler.

## Four-hour training — date to be decided

**Audience:** researchers and developers learning to use EQO.

The full participant training. Block lengths are provisional and will be
adjusted using the timing log and findings from the dry run. The
[full training agenda](training-agenda.md) has the learning outcomes,
facilitator notes, and preparation.

{% include training-agenda-table.md %}
