# Install the EQO remote client

The EQO Python client is a library for reading EQO through its authenticated
HTTPS API. The import name is `eqo`; the current repository distribution name
is `qhpc-ecosystem`. It is not currently published as a separate `eqo-client`
package.

## Before installing

The EQO API client itself uses only the Python standard library. Installing
the currently built `qhpc-ecosystem` distribution, however, also installs its
declared runtime dependencies and includes local EQO components. A smaller
client-only distribution has not been released yet. For this training, use
only a reviewed wheel and checksum supplied by the session operator; do not
install from a public package index.

The session operator must provide these items through the approved internal
channel:

- The reviewed wheel file, exact version, and its SHA-256 checksum.
- The EQO HTTPS Workbench URL.
- The pilot CA certificate, if it is not already trusted by your operating
  system.
- Your own EQO account details and the support contact.

Do not install an unpinned build from a public package index or guess a package
URL. If the operator has not provided the wheel and checksum, use the
Workbench; remote CLI/Python access is not ready for participants yet.

## Create an isolated environment

Python 3.10 or newer is required. Save the operator-provided wheel in a local
folder. Check its checksum against the value sent separately by the operator
before installing. Replace `<wheel-file>` below with the local wheel filename.

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install --no-deps './<wheel-file>.whl'
```

Verify the checksum on macOS/Linux before installation:

```bash
sha256sum '<wheel-file>.whl'
```

### Windows PowerShell

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install --no-deps '.\<wheel-file>.whl'
```

Verify the checksum in PowerShell before installation:

```powershell
Get-FileHash .\<wheel-file>.whl -Algorithm SHA256
```

If PowerShell blocks environment activation, use the environment's interpreter
directly instead:

```powershell
.venv\Scripts\python.exe -m pip install --no-deps '.\<wheel-file>.whl'
```

The `--no-deps` option avoids installing the server distribution's unrelated
runtime dependencies. The client and CLI use Python's standard library.
Jupyter dependencies are installed separately below. Do not substitute a
source checkout's editable install for a participant install.

## Optional Jupyter setup

Jupyter is not required for the Python scripts. To use the notebooks, install
Jupyter in the same environment and register that environment as a kernel:

```bash
python -m pip install 'ipython>=8' ipykernel
python -m ipykernel install --user --name eqo-training --display-name "Python (EQO training)"
```

Launch Jupyter from the activated environment, then select **Python (EQO
training)** as the notebook kernel. In a notebook, `sys.executable` shows the
selected kernel's Python path.

## Check the installation

With the environment activated, confirm that Python can import the client and
show its installed distribution version:

```bash
python -c "from eqo import EQOClient; from importlib.metadata import version; print('eqo import OK; qhpc-ecosystem', version('qhpc-ecosystem'))"
```

Then follow the [read-only Python examples](python/README.md). The examples
prompt for your account and hidden password; they do not save credentials.
Never put a password or token in a command, script, notebook cell, or saved
notebook output.

## TLS and connection check

Keep certificate verification enabled. If the operator provides a CA bundle,
pass its local path with `--ca-bundle` as shown in the Python examples. Do not
use a private IP or an internal API port; use only the HTTPS Workbench URL
provided for the training.

The client walkthroughs are read-only. A successful health response confirms
connectivity and authentication, but the operator must separately confirm
that account authorization and audit attribution work correctly.

To remove only the EQO package from the active environment, run:

```bash
python -m pip uninstall qhpc-ecosystem
```

## Remove the environment

Deactivate the environment, then remove its `.venv` directory when you no
longer need it:

```bash
deactivate
```

On Windows, close terminals using the environment, then delete the `.venv`
folder from the training repository.
