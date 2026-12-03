# EQO client examples

These examples show how to inspect an EQO deployment using the remote CLI or
Python client. They are intended for the December 4 internal training dry run.

The central scientific exercise is the [shared task](../shared-task/): participants
use the same QEC sweep and compare what its evidence can support.

## Choose an example

- [Remote CLI walkthrough](cli/README.md): configure a named endpoint profile,
  check API status, and list capabilities, workflows, and runs.
- [Python script example](python/remote_discovery.py): connect with a hidden
  password prompt and print a compact discovery summary.
- [Jupyter notebook](notebooks/eqo_remote_discovery.ipynb): perform the same
  read-only discovery interactively and inspect service status.
- [Service and data tour notebook](notebooks/eqo_remote_service_tour.ipynb):
  inspect service status, data records, and published resources.
- [Runs and artifacts notebook](notebooks/eqo_runs_and_artifacts.ipynb): inspect
  completed run metadata and its typed artifacts.
- [Python script instructions](python/README.md): inventory services or
  inspect one run on macOS, Windows, or Linux.
- [Workbench section activities](workbench/README.md): guided examples for
  Composer, Knowledge, ChatQEC, Data, and Artifacts.

## Before you start

Read [Install the EQO remote client](INSTALL.md) before using the CLI, Python,
or notebook examples. It explains the isolated Python environment and the
operator-provided package source and version. Jupyter is needed only for the
notebook. If your machine does not trust the pilot CA, obtain
`eqo-pilot-root-ca.crt` through the designated internal channel and pass its
path to the client. Keep TLS verification on.

These examples do not submit workflows or create, change, or delete EQO data.
The remote client deliberately blocks mutations when using proxy Basic Auth.
Use the Workbench for any action that changes state. A successful status
request confirms connectivity and authentication, but does not by itself
confirm per-user authorization or audit behavior.

The remote SDK currently exposes read-only data, run, artifact, workflow,
capability, and service-status calls. Use the Workbench for Composer editing,
Knowledge exploration, and ChatQEC questions; those experiences are covered
in the guided section activities.
