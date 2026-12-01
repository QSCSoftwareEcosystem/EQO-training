# EQO client examples

These examples show how to inspect an EQO deployment using the remote CLI or
Python client. They are intended for the December 4 internal training dry run.

## Choose an example

- [Remote CLI walkthrough](cli/README.md): configure a named endpoint profile,
  check API status, and list capabilities, workflows, and runs.
- [Python script example](python/remote_discovery.py): connect with a hidden
  password prompt and print a compact discovery summary.
- [Jupyter notebook](notebooks/eqo_remote_discovery.ipynb): perform the same
  read-only discovery interactively and inspect service status.

## Before you start

You need Python 3.10 or newer and the EQO client package from the approved
internal source. Jupyter is needed only for the notebook. If your machine does
not trust the pilot CA, obtain `eqo-pilot-root-ca.crt` through the designated
internal channel and pass its path to the client. Keep TLS verification on.

These examples do not submit workflows or create, change, or delete EQO data.
The remote client deliberately blocks mutations when using proxy Basic Auth.
Use the Workbench for any action that changes state. A successful status
request confirms connectivity and authentication, but does not by itself
confirm per-user authorization or audit behavior.
