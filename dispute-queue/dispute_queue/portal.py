"""A stand-in for the retailer's dispute portal.

Behaves like the real one in the ways that matter here:
  * it does NOT de-duplicate: filing the same item twice creates two disputes;
  * a call can time out AFTER the portal already accepted the filing, or BEFORE it did.
    From the caller's side both look the same: PortalTimeout.
"""

from __future__ import annotations

from decimal import Decimal


class PortalTimeout(Exception):
    """The portal did not answer in time. The filing may or may not have been accepted."""


class FakePortal:
    def __init__(self, timeout_before=(), timeout_after=()):
        self.disputes: list[tuple[str, str, Decimal]] = []  # (dispute_id, item_id, amount)
        self._timeout_before = set(timeout_before)  # request never lands, once
        self._timeout_after = set(timeout_after)  # filing is accepted, then the call times out, once

    def file_dispute(self, item_id: str, amount: Decimal) -> str:
        if item_id in self._timeout_before:
            self._timeout_before.discard(item_id)
            raise PortalTimeout(f"timeout before accept: {item_id}")
        dispute_id = f"D-{len(self.disputes) + 1:04d}"
        self.disputes.append((dispute_id, item_id, amount))
        if item_id in self._timeout_after:
            self._timeout_after.discard(item_id)
            raise PortalTimeout(f"timeout after accept: {item_id}")
        return dispute_id

    def find_disputes(self, item_id: str) -> list[str]:
        """Dispute ids the portal currently holds for this item (read-only, never times out)."""
        return [d for d, i, _ in self.disputes if i == item_id]
