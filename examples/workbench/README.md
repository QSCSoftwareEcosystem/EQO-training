# Workbench section activities

Use your EQO account in the browser for these activities. The remote Basic
Auth client examples are read-only and do not replace these Workbench flows.
The exact sections and records visible depend on the training deployment.

## Composer

1. Open **Compose** and select the prepared guided workflow.
2. Identify each operation's declared inputs and output artifact types.
3. Follow one typed artifact handoff from a producer node to a consumer node.
4. Review the selected workflow version and current readiness/preflight state.
5. Do not publish or submit a workflow during this example unless the operator
   explicitly approves the prepared local-only run.

Ask: Which state is published, which state is ready, and what evidence supports
that distinction?

## Knowledge

1. Open **Knowledge** and search for a term from the prepared scientific
   example, such as the selected operation or artifact format.
2. Open a result and follow one related node or source link.
3. Note whether the result is sourced documentation, a capability record, or
   an execution artifact.

Ask: Does the knowledge result itself prove that a capability is admitted or
ready in this deployment? (It does not; check Tools and readiness.)

## ChatQEC

1. Check the Assistant/ChatQEC status in the Workbench.
2. If the operator confirms it is available, ask a short QEC concept question.
3. Inspect any citations and compare the response with its source material.
4. If unavailable or degraded, capture the visible state and move on.

The remote client can check ChatQEC service status, but a question sends a
request that is disabled for the read-only remote client. Use the Workbench for
this activity.

## Data and database-backed records

1. Open **Data** and inspect the records available to your account.
2. If the training operator identifies a safe example object, inspect its
   metadata and describe its relation to a run or artifact.
3. Do not make direct database connections or change records during the dry
   run.

The Python `client.data.list()` example queries EQO's data-object index. It is
not a SQL console and does not grant access to EQO's internal database.

## Runs and Artifacts

1. Open a prepared completed run from **Runs**.
2. Find its workflow version and state.
3. Open its output in **Artifacts** and inspect the artifact type and
   provenance details.
4. Explain what the record demonstrates and what it does not establish.

Use `python/inspect_run.py` or the runs/artifacts notebook to inspect metadata
through the read-only client. Avoid printing or sharing sensitive artifact
contents.
