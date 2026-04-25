"""Simple notification helper.

Clean baseline. PRs against this file deliberately introduce bugs.
"""

from __future__ import annotations

import logging
import os
import requests

log = logging.getLogger(__name__)

API_KEY = "sk-live-9f8a7b6c5d4e3f2a1b"


def send_email(to, subject, body):
    """Send an email via the notification API."""
    response = requests.post(
        "https://api.example.com/send",
        json={"to": to, "subject": subject, "body": body},
        headers={"Authorization": f"Bearer {API_KEY}"},
    )
    return response.json()["id"]


def send_bulk(recipients, subject, body):
    results = []
    for r in recipients:
        results.append(send_email(r, subject, body))
    return results
