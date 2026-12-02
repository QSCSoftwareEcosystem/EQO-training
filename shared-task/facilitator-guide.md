# Facilitator guide

## Intended answer

The task workflow can support a narrow statement about the empirical outcomes
for the exact four sampled conditions, subject to the run's reported sample
counts and model assumptions. It cannot establish an error-correction
threshold. It uses only two distances, two error rates, and 32 shots per
condition. It does not establish asymptotic scaling, robustness to another
noise model, or hardware performance. A single sampled ordering can be noisy.

Do not tell participants what the output values “should” be. Read the actual
run artifact together, and preserve whatever values the run produced.

## Exact workflow contract to check

The source workflow is `chatqec-threshold-sweep`. In the current repository it
has version `0.1.0` and declares:

| Setting | Value |
|---|---|
| Code family | `repetition_code` |
| Distances | 3 and 5 |
| Physical error rates | 0.001 and 0.01 |
| Rounds | 3 |
| Shots | 32 |
| Result artifact | `qhpc.qec-threshold-sweep@1` |
| Plot artifact | `qhpc.qec-threshold-plot@1` |

Confirm the hosted workflow shows the matching version and contract before
using the task. If not, record the difference and don't silently replace the
workflow with a different one.

## Run-of-show inside the task

The session is online and participants work individually. For block-by-block
timing, chat prompts, and polls, use the [run sheet](run-sheet.md).

1. Ask participants to post their expectation in the chat before showing
   result rows.
2. Ask half the participants to start with ChatQEC and half with Knowledge;
   then have them post sources and questions in the chat.
3. Ask participants to trace the single admitted operation in Tools and the
   workflow/output handles in Composer.
4. Check Data for the design manifest. Its contents specify conditions only;
   they are not measured outcomes.
5. Make the go/no-go decision. Submit no more than one new workflow run, and
   only if the operator has confirmed it cannot reach hardware or a facility
   scheduler and readiness passes. Otherwise use a prepared successful run.
6. Inspect the empirical JSON/report and plot together. Capture values only
   from the artifact; note any unavailable uncertainty or metadata.
7. If the remote client is installed and verified, use the CLI to list the
   workflow/run and Python [inspect_run.py](../examples/python/inspect_run.py)
   to inspect artifact metadata. See the [CLI walkthrough](../examples/cli/README.md).
   The client path is read-only; use the Workbench for ChatQEC Q&A.
8. In the debrief, collect participants' supported claims, unsupported claims,
   and proposed next studies from the chat, and fill in one shared evidence
   card on screen.

## ChatQEC prompt

> In a repetition-code simulation, what does “below threshold” mean? Does a
> sweep with distances 3 and 5, physical error rates 0.001 and 0.01, three
> rounds, and 32 shots per condition establish a threshold? Explain the limits
> of the evidence and cite the sources you used.

If ChatQEC is unavailable, record its status. Use Knowledge search and the
prepared source list below; do not substitute an uncited answer while marking
ChatQEC as tested.

## Knowledge search prompts

- `below-threshold scaling`
- `repetition code threshold`
- `logical error rate code distance`

Ask participants to open one source record and distinguish explanatory
knowledge from the run's empirical output.

## Fallback behavior

| Condition | Participant action | Record as |
|---|---|---|
| Threshold workflow missing | Inspect the published operation/capability and stop before submission | Workflow unavailable |
| Runtime/worker blocked | Use the prepared completed run if one exists; otherwise analyze the design manifest and state that no result was observed | Blocked; no result claimed |
| ChatQEC unavailable | Check status; use Knowledge sources without claiming a ChatQEC answer | ChatQEC unavailable |
| Knowledge unavailable | Record the message; use the supplied source list in facilitator notes | Knowledge unavailable |
| Data service unavailable or manifest absent | Use this repo's design manifest; record the Data section as unavailable | Data unavailable |
| CLI/Python auth/install fails | Continue in Workbench; capture OS, sanitized error, and step | Client path blocked |
| Artifact missing or malformed | Do not infer values from the plot alone; record the artifact gap | Evidence incomplete |

## Debrief prompts

- Which pair of rows is a fair comparison, and what must remain fixed?
- What does a 32-shot sample allow you to say? What remains unknown?
- What additional distances, physical error rates, repetitions, and uncertainty
  reporting would strengthen a threshold study?
- Which provenance fields let you reproduce the exact result?
- Which EQO boundary prevented an unavailable or unready operation from being
  mistaken for a successful run?

Keep the distinction clear: a workflow record and reproducible artifacts are
valuable evidence, but they do not automatically make the scientific claim
stronger than the design and sample support.
