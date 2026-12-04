# Install the EQO remote client

The EQO remote client, `eqo-client`, gives you the `eqo` command and the `eqo`
Python library. Both read EQO through its HTTPS API; they cannot submit or
change anything. The client is a single small file with no other dependencies,
so installing it downloads nothing.
Install it before the session day, not during the session.

## What you need

- The client: download
  [eqo-client-0.1.0-gad8e668.zip](../downloads/eqo-client-0.1.0-gad8e668.zip).
  It contains one wheel file, `eqo_client-0.1.0+gad8e668-py3-none-any.whl`.
- The pilot CA certificate, if your operating system doesn't already trust it:
  download [eqo-pilot-root-ca.crt](../downloads/eqo-pilot-root-ca.crt) and
  check its fingerprint (see below).

The session operator sends you these through the approved internal channel:

- The wheel's SHA-256 checksum, so you can check the download.
- The EQO HTTPS Workbench URL.
- Your own EQO account details and the support contact.

### Check the certificate

The certificate is the root `Caddy Local Authority - 2026 ECC Root`, valid
until September 14, 2036. Its SHA-256 fingerprint must be:

```text
DB:EE:CC:95:93:9F:69:BC:9E:06:57:88:4A:B7:29:39:E6:3E:38:E2:75:F7:18:11:43:E2:5D:62:4E:3D:31:9D
```

On macOS or Linux:

```bash
openssl x509 -in eqo-pilot-root-ca.crt -noout -fingerprint -sha256
```

On Windows (PowerShell):

```powershell
$c = [Security.Cryptography.X509Certificates.X509Certificate2]::new((Resolve-Path eqo-pilot-root-ca.crt).Path)
([Security.Cryptography.SHA256]::Create().ComputeHash($c.RawData) | ForEach-Object { $_.ToString('X2') }) -join ':'
```

If the fingerprint differs, don't use the file; ask the operator.

Install only the wheel from this page, never a package of the same name from a
public package index. If you haven't received the checksum, use the Workbench
instead; remote access isn't ready for you yet.

You also need Python 3.10 or newer.

## 1. Get the training repository

The Python examples run from this repository's folder. Either clone it:

```bash
git clone https://github.com/QSCSoftwareEcosystem/EQO-training.git
cd EQO-training
```

or download
[the ZIP file](https://github.com/QSCSoftwareEcosystem/EQO-training/archive/refs/heads/main.zip),
extract it, and open a terminal in the extracted `EQO-training-main` folder.

Extract the downloaded ZIP file into this folder, so the `.whl` file sits next
to `README.md`. In the commands below, replace `<wheel-file>` with its name,
without `.whl`.

## 2. Check the wheel's checksum

Do this before installing. Compare the output with the checksum the operator
sent. If they differ, stop and contact the operator.

macOS:

```bash
shasum -a 256 '<wheel-file>.whl'
```

Linux:

```bash
sha256sum '<wheel-file>.whl'
```

Windows PowerShell:

```powershell
Get-FileHash .\<wheel-file>.whl -Algorithm SHA256
```

## 3. Install in a separate Python environment

The client goes into its own environment (`.venv`), so it doesn't touch the
rest of your Python setup.

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --no-index './<wheel-file>.whl'
```

### Windows PowerShell

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --no-index '.\<wheel-file>.whl'
```

If PowerShell blocks `Activate.ps1`, skip that line and call the environment's
programs by their full path instead, in this step and in every later command:
use `.venv\Scripts\python.exe` wherever a command says `python`, and
`.venv\Scripts\eqo.exe` wherever it says `eqo`.

`--no-index` makes pip install only the file you checked, without contacting
any package index.

Use a new environment. If you already have the full EQO package
(`qhpc-ecosystem`) installed somewhere, don't install `eqo-client` into that
environment: both provide the `eqo` command.

## 4. Check the installation

With the environment active, check the installed version:

```bash
eqo --version
```

It shows `eqo (eqo-client 0.1.0+g…)`; the part after `+g` identifies the build.
Include this line when you report a problem. Then check that the Python library
loads:

```bash
python -c "from eqo import EQOClient; print('eqo import OK')"
```

Finally, connect to EQO. Use the Workbench URL from the operator. Leave out
`--ca-bundle` if your system already trusts the pilot CA; otherwise use the
path where you saved
[eqo-pilot-root-ca.crt](../downloads/eqo-pilot-root-ca.crt).

```bash
eqo remote profile add training https://eqo.example.org
eqo remote status training --ca-bundle /path/to/eqo-pilot-root-ca.crt
```

The command asks for your account and password; the password isn't shown as
you type. A working connection reports `"status": "ok"`. Tell the operator
whether this worked and which operating system you used.

## 5. Optional: Jupyter

You need Jupyter only for the notebooks, not for the scripts. To use them,
install Jupyter in the same environment and register it as a kernel:

```bash
python -m pip install 'ipython>=8' ipykernel
python -m ipykernel install --user --name eqo-training --display-name "Python (EQO training)"
```

Start Jupyter from the active environment and choose the
**Python (EQO training)** kernel. In a notebook, `sys.executable` shows which
Python the kernel uses.

## Next steps

- [CLI walkthrough](cli/README.md)
- [Python examples](python/README.md)

The examples ask for your account and password each time and don't save them.
Never put a password or token in a command, script, notebook cell, or saved
notebook output. Keep certificate verification on, and use only the HTTPS
Workbench URL provided for the training, never a private IP address or an
internal API port.

A working `status` check confirms connection and sign-in. The operator still
checks separately that your account's permissions and audit records are
correct.

## Remove the client

To remove only the client package, with the environment active:

```bash
python -m pip uninstall eqo-client
```

To remove everything, run `deactivate` (on Windows, close the terminals that
use the environment), then delete the `.venv` folder.

## About the package

The package is called `eqo-client`; in Python you import it as `eqo`. It
contains only the read-only client: no server, Workbench, or worker code.
