# Dry-run assignments

The December 4 session is a rehearsal of the EQO training. You are here to
test the training, not only to take it. Do the
[shared task](participant-brief.md) as a participant would, and carry out one
assignment from this page alongside it. The facilitator tells you which one
before the session.

There are two tracks:

- **Training evaluators (E1–E3)** judge timing, materials, and whether the
  task teaches what it should.
- **Developers (D1–D3)** judge how the platform behaves: services, readiness,
  runs, artifacts, and the client path.

## Ground rules

- **Report; don't fix.** If something is broken or unclear, record it and carry
  on the way a participant would. Don't work around it with knowledge a normal
  participant wouldn't have, and say so if you had to.
- **Stay inside the boundaries.** No hardware or facility-scheduler work, no
  changes to workflow parameters, no direct database access, no extra runs.
  Testing a blocked state means observing it, not forcing it.
- **Note the time.** Each finding is more useful with the block or clock time
  it happened.
- **Notes now, report later.** During the session, jot short notes with the
  time. Don't stop to write full findings; you'd miss what happens next.
- **No secrets in reports.** Leave out passwords, tokens, internal hostnames,
  and private artifact contents. Paste error messages only after removing
  those.

## How to report

After the session, turn your notes into the [findings report](findings.html).
It keeps a draft in your browser and exports everything as one Markdown file.
Send it to the facilitator by the end of the day on December 4.

The individual evidence card is optional in the dry run. The facilitator fills
in one shared card with the group in the debrief.

Use one severity per finding:

| Severity | Meaning |
|---|---|
| **Blocker** | Stops a participant from finishing a block, or breaks a safety boundary. Must be fixed before the real training. |
| **Major** | Wrong, misleading, or confusing; a participant could get past it only with help. |
| **Minor** | Wording, layout, or polish. |
| **Idea** | A suggestion, not a defect. |

## Track A: training evaluators

### E1 · Timing and pacing

**Before:** read the [run sheet](run-sheet.md) and the
[agenda](../agenda.md).

**During:**

- Fill in the timing log in the run sheet: the actual start and end of every
  block.
- For each block, note whether the instructions were enough to start working
  within a minute, and where people waited or rushed.
- Note where the chat check-ins worked as a progress signal and where they
  didn't.

- Compare the actual timings with the block lengths in the
  [four-hour training agenda](../training-agenda.md).

**Deliver:** the completed timing log, and the three blocks that most need
more or less time, in this session and in the four-hour agenda.

### E2 · Materials against the real Workbench

**Before:** read the [participant brief](participant-brief.md), the
[participant checklist](../participant-checklist.md), and the
[evidence card](evidence-card.html). Don't open the facilitator guide; you
should see only what participants see.

**During:**

- Follow the brief and checklist literally, step by step.
- Record every place where a section name, label, button, or step in the
  materials doesn't match what the Workbench shows.
- Record broken links, instructions that can be read two ways, and steps that
  assume knowledge a new user wouldn't have.

**Deliver:** a findings list with the page and sentence each one refers to.

### E3 · Scientific outcome and debrief

**Before:** read the [facilitator guide](facilitator-guide.md), including the
intended answer.

**During:**

- Judge whether participants reach the intended answer on their own, without
  being told. Note where they were led to it.
- Rate the ChatQEC answer: is it correct, does it cite sources, and do the
  citations support what it says?
- Check whether the shared evidence card captures what the debrief needs, and
  whether the debrief questions fit in 15 minutes.
- Compare the opening and closing poll results.
- Read the [four-hour training agenda](../training-agenda.md) and judge
  whether it covers what this session missed.

**Deliver:** whether the session met its learning outcomes (see the
[agenda](../agenda.md)), and what to change in the task or debrief.

## Track B: developers

### D1 · Services and readiness states

**Before:** read the [operator preflight](operator-preflight.md).

**During:**

- Record the state of each service at the start and at the end of the
  session: Overview, Tools, Composer, worker/runtime, ChatQEC, Knowledge,
  Data, Runs, and Artifacts.
- Check whether a participant can tell what is ready, blocked, degraded, or
  simulated from the Workbench alone.
- Check that the go/no-go decision matches what the Workbench shows.
- Capture error and status messages verbatim, after removing secrets.

**Deliver:** a service state table (start and end) and a findings list for
unclear or wrong states.

### D2 · CLI and Python client

**Before:** install the client on your own machine by Thursday, December 3,
following the [installation guide](../examples/INSTALL.md), up to and including
`eqo remote status training`. Tell the facilitator your operating system, so
the group covers more than one. Report any step of the guide that was unclear
or didn't work as written.

**During:**

- Run the [CLI walkthrough](../examples/cli/README.md) and the
  [run-inspection script](../examples/python/inspect_run.py) against the
  shared run on your own. The session only has a 5-minute operator demo, so
  start once the run ID is posted (around 10:50), alongside the other blocks.
- Check that the workflow ID, version, run state, and artifact list match what
  the Workbench shows.
- Check that the client stays read-only and that error messages say what to
  do.

**Deliver:** your OS and client version, each command's result, and any
mismatch with the Workbench.

### D3 · Run, artifacts, and provenance

**Before:** read the [task overview](overview.html) and the
[design manifest](data/design-manifest.csv).

**During:**

- Check the shared run's artifacts: the `qhpc.qec-threshold-sweep@1` result
  and the `qhpc.qec-threshold-plot@1` plot both exist and open.
- Check that the result rows match the four manifest conditions (distance,
  error rate, rounds, shots).
- Check whether the provenance shown is enough to reproduce the result:
  workflow version, parameters, runtime, and timestamps.
- Check that nothing in the run or artifacts could be mistaken for hardware or
  facility evidence.
- Check whether the design manifest is reachable through Data, as the brief
  says.

**Deliver:** an artifact and provenance checklist, with any missing or
mismatched fields.

## Everyone, at the end

In the committee debrief (11:38), give your top finding in one sentence.
After the session, answer the feedback questions in the
[participant checklist](../participant-checklist.md), and add your single most
important recommendation for the real training to your findings report.
