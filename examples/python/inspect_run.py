"""Inspect a run and list its artifact metadata without changing server state."""

from __future__ import annotations

import argparse

from client_setup import connect


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("endpoint", help="HTTPS Workbench origin for the session")
    parser.add_argument("run_id", help="run identifier visible in the Workbench")
    parser.add_argument("--ca-bundle", help="PEM CA bundle path")
    args = parser.parse_args()

    client = connect(args.endpoint, args.ca_bundle)
    run = client.runs.get(args.run_id)
    print("Run:", run.id)
    print("State:", run.state)
    print("Workflow:", run.metadata.get("workflow_id"))
    print("Workflow version:", run.metadata.get("workflow_version"))
    print("\nArtifacts:")
    for artifact in run.artifacts:
        print(
            f"- {artifact.id} | {artifact.artifact_type} | "
            f"checksum={artifact.metadata.get('checksum', 'not reported')}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
