"""Print a compact, read-only inventory of EQO services and data."""

from __future__ import annotations

import argparse

from client_setup import connect


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("endpoint", help="HTTPS Workbench origin for the session")
    parser.add_argument("--ca-bundle", help="PEM CA bundle path")
    args = parser.parse_args()

    client = connect(args.endpoint, args.ca_bundle)
    print("API status:", client.health())

    print("\nChatQEC status (a question is a separate Workbench activity):")
    print(client.assistant.status())

    print("\nEngagement resources:")
    for resource in client.engagement.list():
        print(f"- {resource.get('title', resource.get('id', '(untitled)'))}")

    print("\nData service:")
    data = client.data.list()
    print("Available:", data.get("available", False))
    if not data.get("available"):
        print("Reason:", data.get("reason", "not reported"))
    else:
        for item in data.get("objects", []):
            print(f"- {item.get('key')} ({item.get('size')} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
