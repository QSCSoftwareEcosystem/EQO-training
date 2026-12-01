"""Read-only EQO endpoint discovery using the remote Python client."""

from __future__ import annotations

import argparse
from getpass import getpass

from eqo import EQOClient


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("endpoint", help="HTTPS Workbench origin for the session")
    parser.add_argument(
        "--ca-bundle",
        help="PEM CA bundle path; omit if the operating system trusts the pilot CA",
    )
    args = parser.parse_args()

    username = input("EQO account: ").strip()
    if not username:
        parser.error("EQO account name cannot be empty")
    password = getpass("EQO password: ")
    if not password:
        parser.error("EQO password cannot be empty")

    client = EQOClient.connect(
        args.endpoint,
        basic_auth=(username, password),
        ca_bundle=args.ca_bundle,
    )
    print("API:", client.health()["api"])

    print("\nCapabilities")
    for item in client.capabilities.list():
        print(f"- {item.get('id', '(no id)')}: {item.get('title', '(untitled)')}")

    print("\nPublished workflows")
    for item in client.workflows.list():
        print(f"- {item.get('id', '(no id)')} {item.get('version', '')}")

    print("\nRecent run records")
    for run in client.runs.list()[:10]:
        print(f"- {run.id}: {run.state}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
