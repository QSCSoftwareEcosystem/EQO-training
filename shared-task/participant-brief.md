# Participant brief

This session is a dry run. Do the task below as a participant would, and
carry out your [dry-run assignment](dry-run.md) alongside it. In the dry run,
your own evidence card is optional; the group fills in one shared card in the
debrief.

## Challenge

An EQO workflow has sampled a repetition-code model at two code distances and
two physical error rates. A colleague says, “The distance-five curve looks
better, so we've demonstrated that we are below threshold.” Decide whether
that conclusion is justified.

Your job is to assemble a defensible answer from EQO evidence. You are not
being graded on obtaining a particular error rate. Different finite samples
may vary.

## How the online session works

Everyone works individually, from their own Workbench account, on the same
prepared EQO environment and task manifest. The facilitator shares their
screen to introduce each step; then you work on your own and post short
answers in the meeting chat. The operator runs or opens the single shared run
on screen, so everyone inspects the same run ID.

The facilitator may ask you to take one of these lenses and report on it in
the debrief. Work through the whole task either way:

- **Scientific questioner:** ask ChatQEC what a threshold claim means and
  identify assumptions; then verify a relevant concept in Knowledge.
- **Workflow investigator:** inspect Tools and Composer; record the workflow
  ID/version, operation, typed outputs, parameters, and readiness state.
- **Data/evidence investigator:** find the shared design manifest in Data (or
  use this repository copy if Data is unavailable), then inspect the run and
  empirical output artifact.
- **Reproducibility reviewer:** use CLI or Python read-only commands, if the
  client is available, to independently find the same workflow/run metadata.

At the end, the whole group compares conclusions.

## Steps

1. **Form an expectation.** Before looking at the output, post in the chat what
   you expect when code distance changes while the physical error rate is held
   fixed.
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
8. **Compare conclusions.** In the debrief, post your supported claim,
   unsupported claim, and next experiment in the chat. Discuss how provenance,
   readiness, and citations changed your confidence in the conclusion.

If remote client access is ready, use the [CLI walkthrough](../examples/cli/README.md)
or [Python run-inspection script](../examples/python/inspect_run.py) for the
read-only cross-check. Otherwise continue with the Workbench evidence.

## Submission

Keep your own [evidence card](evidence-card.html) as you work, online or with
the [Markdown template](observation-sheet.md), and send it if the facilitator
asks. During the debrief the facilitator fills in one shared card with the
group. Do not include passwords, tokens, private artifacts, or personal
information.
