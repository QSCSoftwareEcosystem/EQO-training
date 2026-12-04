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

## Scientific examples

Each of these notebooks starts from a research question and chains several
EQO tools to answer it:

- [Trotter accuracy against T-count](notebooks/science_trotter_cost.ipynb):
  how many product-formula steps a target accuracy needs for a critical
  transverse-field Ising chain, and what it costs in T gates (OpenQEvo,
  NWQ-Sim, NWQEC).
- [Surface-code threshold](notebooks/science_qec_threshold.ipynb): below which
  physical error rate a larger code distance helps, with an independent
  cross-check (ChatQEC sweep, FTPrimitiveBench, LightStim).
- [KCuF₃ spinons against neutron data](notebooks/science_kcuf3_spinons.ipynb):
  build the spin chain from the QSC materials record, compute S(q,ω) with
  OpenQEvo propagators, compare it with the MAPS measurement, and find the
  Trotter error the spectrum tolerates (materials data, OpenQEvo). Needs the
  materials data in EQO's data store or `KCUF3_DATA_DIR`.
- [IQM hardware against the ideal](notebooks/science_iqm_hardware.ipynb):
  a Bell pair against an NWQ-Sim reference, and a Steane logical qubit with and
  without decoding (FTQC, IQM worker, NWQ-Sim). Needs an admitted IQM
  `quantum-backend` worker; with `--iqm-simulation` the results are labelled
  as simulated.

Each notebook has two modes. In **run mode** it submits its workflows and
groups the runs in an EQO study, which needs an endpoint that accepts
submissions (EQO Local or an access token). In **review mode** (set
`EQO_STUDY_ID`) it reads an existing study and repeats the analysis without
submitting anything. Review mode works with the read-only training accounts.
These notebooks also need `numpy` and `matplotlib`.

## Before you start

Read [Install the EQO remote client](INSTALL.md) before using the CLI, Python,
or notebook examples. It explains the isolated Python environment and the
operator-provided package source and version. Jupyter is needed only for the
notebook. If your machine does not trust the pilot CA, download
[eqo-pilot-root-ca.crt](../downloads/eqo-pilot-root-ca.crt), check its
fingerprint as described in the install guide, and pass its path to the client.
Keep TLS verification on.

Apart from the scientific notebooks in run mode, these examples do not submit
workflows or create, change, or delete EQO data.
The remote client deliberately blocks mutations when using proxy Basic Auth.
Use the Workbench for any action that changes state. A successful status
request confirms connectivity and authentication, but does not by itself
confirm per-user authorization or audit behavior.

The remote SDK currently exposes read-only data, run, artifact, workflow,
capability, and service-status calls. Use the Workbench for Composer editing,
Knowledge exploration, and ChatQEC questions; those experiences are covered
in the guided section activities.
