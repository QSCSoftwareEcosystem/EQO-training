# Python script examples

Run these from the repository root after installing the EQO client from the
approved internal source. Each script prompts for your account and password;
the password is hidden and is not written to the script or shell history.

On macOS or Linux, pass the CA bundle path like this:

```bash
python examples/python/service_inventory.py https://eqo.example.org \
  --ca-bundle "$HOME/Downloads/eqo-pilot-root-ca.crt"
python examples/python/inspect_run.py https://eqo.example.org RUN_ID \
  --ca-bundle "$HOME/Downloads/eqo-pilot-root-ca.crt"
```

In PowerShell, use the same commands with a Windows path:

```powershell
python examples/python/service_inventory.py https://eqo.example.org `
  --ca-bundle "$HOME\Downloads\eqo-pilot-root-ca.crt"
python examples/python/inspect_run.py https://eqo.example.org RUN_ID `
  --ca-bundle "$HOME\Downloads\eqo-pilot-root-ca.crt"
```

Omit `--ca-bundle` only if the operating system already trusts the pilot CA.
Keep certificate verification enabled. The examples inspect metadata and
service status; they do not submit workflows or modify the EQO deployment.
