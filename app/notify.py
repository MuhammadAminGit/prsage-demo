"""Simple notification helper.

Clean baseline. PRs against this file deliberately introduce bugs.
"""

from __future__ import annotations

import logging

log = logging.getLogger(__name__)


def send_email(to: str, subject: str, body: str) -> bool:
    """Pretend to send an email. Returns True on success."""
    if not to or "@" not in to:
        log.warning("invalid recipient: %s", to)
        return False
    log.info("would send email to=%s subject=%s", to, subject)
    return True
