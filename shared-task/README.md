---
permalink: /shared-task/overview.html
title: Task overview
---
# Shared task: Is this evidence enough to claim a threshold?

## The scientific question

An EQO workflow sweeps a repetition-code model across two code distances and
two physical error rates. The plot appears to suggest that larger distance
helps. **What can this run actually support, and what additional evidence
would be needed to make a threshold claim?**

All participants use the same task design, workflow, deployment, and success
criteria. They work individually in an online session and compare their reasoning and evidence—not speed or a single “winning”
number.

## Why this is a useful EQO task

Participants use ChatQEC to frame the scientific question, Knowledge to find
the relevant concepts, Tools to inspect the admitted operation, Composer to
inspect the typed workflow, Data to find the shared design manifest, and Runs
and Artifacts to analyze the actual empirical output. The CLI/Python clients
provide a read-only way to inspect the same published workflow and run record.

The task uses the existing `chatqec-threshold-sweep` workflow when that exact
workflow is visible and its preflight passes. Its current definition uses a
repetition code, distances 3 and 5, physical error rates 0.001 and 0.01, three
rounds, and 32 shots. The workflow's output is empirical; it explicitly does
not infer a threshold. Do not alter the workflow or parameter values during
the training.

The included [design manifest](data/design-manifest.csv) records those
conditions; it is not measurement data. The empirical data must come from the
EQO run artifact or a prepared run artifact. Do not invent or pre-fill results.

## Shared task outputs

The group produces one shared evidence card in the debrief (participants may
also keep their own) with:

1. Its initial expectation and one ChatQEC or Knowledge source.
2. The published workflow ID/version and the readiness decision.
3. The empirical rows from the run artifact, including shot counts.
4. One claim supported by the evidence, one claim not supported, and why.
5. One next experiment that would reduce uncertainty.
6. Any EQO section or service that was missing, blocked, or confusing.

See the [participant brief](participant-brief.md),
[facilitator guide](facilitator-guide.md),
[observation sheet](observation-sheet.md), and
[operator preflight](operator-preflight.md).

## Safety and interpretation

- This is a bounded simulator exercise. It makes no hardware or facility
  claim.
- Submit at most one approved run. If readiness is blocked or uncertain, use a
  prepared completed run and record the block.
- Do not call a small finite sweep a threshold measurement. Compare only like
  physical-error-rate conditions and report sample counts and limitations.
- Do not access EQO's internal SQL database directly. The Data area is the
  supported interface for shared data objects.
- Remote CLI and Python examples are read-only. Use the Workbench for ChatQEC
  questions and any state-changing action.
