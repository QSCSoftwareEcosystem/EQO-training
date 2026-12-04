# Remote CLI walkthrough

Before starting, follow [Install the EQO remote client](../INSTALL.md). The
`eqo` command is included in the operator-approved client distribution.

The remote CLI uses the Workbench's HTTPS origin and API route. It stores only
the endpoint profile; each command prompts for your account and password. The
password prompt does not echo your input.

## 1. Add the endpoint profile

Use the HTTPS Workbench URL supplied for the session. Do not put a username or
password in the URL.

```bash
eqo remote profile add training https://eqo.example.org
eqo remote profile show training
```

## 2. Check the API connection

If the pilot CA is not installed in your operating system's trust store, pass
the path of [eqo-pilot-root-ca.crt](../../downloads/eqo-pilot-root-ca.crt)
(check its fingerprint first, see the
[install guide](../INSTALL.md#check-the-certificate)). The same option works on Windows, macOS, and Linux; use the
path syntax for your OS.

```bash
eqo remote status training --ca-bundle /path/to/eqo-pilot-root-ca.crt
```

Expected response includes `"status": "ok"` and `"api": "qhpc/v1"`.

## 3. Explore read-only records

```bash
eqo remote capabilities list training --ca-bundle /path/to/eqo-pilot-root-ca.crt
eqo remote workflows list training --ca-bundle /path/to/eqo-pilot-root-ca.crt
eqo remote runs list training --ca-bundle /path/to/eqo-pilot-root-ca.crt
```

Use the built-in help to see the commands available in the installed client:

```bash
eqo remote --help
eqo remote workflows --help
```

If your operating system already trusts the pilot CA, omit `--ca-bundle`.
Never turn off TLS certificate verification.

## Troubleshooting

- **401:** check that you entered your own EQO account and password.
- **403:** authentication succeeded, but the account is not allowed to read
  that resource; contact the session operator.
- **TLS/certificate error:** confirm the CA file path and that it is the
  operator-provided CA certificate.
- **API/version error:** capture the sanitized error text and contact the
  operator. Do not paste passwords, authorization headers, or tokens into a
  report.

These commands are read-only. They cannot submit or cancel runs, publish
workflows, modify artifacts, or change deployment services.

The current remote CLI does not expose Knowledge, ChatQEC prompts, database
queries, or artifact downloads. Use the Workbench section guide for those
activities; the Python examples demonstrate the supported read-only API
surfaces.
