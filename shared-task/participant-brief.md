# Participant brief

## Challenge

An EQO workflow has sampled a repetition-code model at two code distances and
two physical error rates. A teammate says, “The distance-five curve looks
better, so we've demonstrated that we are below threshold.” Decide whether
that conclusion is justified.

Your job is to assemble a defensible answer from EQO evidence. You are not
being graded on obtaining a particular error rate. Different finite samples
may vary.

## Work as one shared task

Use the same prepared EQO environment and task manifest as the other teams.
Assign four rotating roles so everyone sees more than one area:

- **Scientific questioner:** ask ChatQEC what a threshold claim means and
  identify assumptions; then verify a relevant concept in Knowledge.
- **Workflow investigator:** inspect Tools and Composer; record the workflow
  ID/version, operation, typed outputs, parameters, and readiness state.
- **Data/evidence investigator:** find the shared design manifest in Data (or
  use this repository copy if Data is unavailable), then inspect the run and
  empirical output artifact.
- **Reproducibility reviewer:** use CLI or Python read-only commands, if the
  client is available, to independently find the same workflow/run metadata.

Rotate roles after the first pass if time allows. Compare reasoning across
teams at the end.

## Steps

1. **Form an expectation.** Before looking at the output, write what you expect
   when code distance changes while the physical error rate is held fixed.
2. **Ask and verify.** Use ChatQEC to ask what a threshold means and what
   evidence supports it. Search Knowledge for “below-threshold scaling” or
   “repetition code threshold.” Record a citation or source title.
3. **Inspect the admitted workflow.** In Tools, find the threshold-sweep
   capability. In Composer, open `chatqec-threshold-sweep`; verify its
   published version, fixed conditions, and typed result/plot artifacts.
4. **Check the shared design data.** Find `design-manifest.csv` in Data if the
   operator has staged it. Compare its four conditions with the workflow. If
   it is absent, record that and use this repo's copy; do not treat absence as
   a scientific result.
5. **Check readiness.** Review the visible worker/runtime and workflow
   preflight. Stop if blocked, degraded, or unclear. Use the prepared completed
   run if the operator has approved that fallback.
6. **Inspect empirical evidence.** Open the run and
   `qhpc.qec-threshold-sweep@1` result artifact. Record rows, shots, and any
   uncertainty information actually present. Do not make up missing fields.
7. **Answer the challenge.** State what the sample supports, what it does not
   establish, and which follow-up experiment would help. Keep the same-
   physical-error-rate comparisons separate.
8. **Compare reports.** Share evidence cards. Discuss how provenance, readiness,
   and citations changed your confidence in the conclusion.

If remote client access is ready, use the [CLI walkthrough](../examples/cli/README.md)
or [Python run-inspection script](../examples/python/inspect_run.py) for the
read-only cross-check. Otherwise continue with the Workbench evidence.

## Submission

Complete one [evidence card](evidence-card.html) per team, online or with the
[Markdown template](observation-sheet.md). Do not include
passwords, tokens, private artifacts, or personal information.
