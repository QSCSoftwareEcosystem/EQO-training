"""Shared interactive connection helper for the EQO training scripts."""

from __future__ import annotations

from getpass import getpass

from eqo import EQOClient


def connect(endpoint: str, ca_bundle: str | None = None) -> EQOClient:
    """Connect with a hidden password prompt; never persist credentials."""
    username = input("EQO account: ").strip()
    if not username:
        raise ValueError("EQO account name cannot be empty")
    password = getpass("EQO password: ")
    if not password:
        raise ValueError("EQO password cannot be empty")
    client = EQOClient.connect(
        endpoint,
        basic_auth=(username, password),
        ca_bundle=ca_bundle,
    )
    del password
    return client
