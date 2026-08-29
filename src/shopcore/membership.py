"""Membership tiers, points, and free shipping.

Requirements (see docs/requirements.md):
  REQ-MBR-001: Tier by annual spend (dollars):
               BRONZE 0-999, SILVER 1000-4999, GOLD 5000 and up.
  REQ-MBR-002: Orders with a subtotal of $35.00 OR MORE ship free.
  REQ-MBR-003: Base points = whole dollars spent // 10.
               SILVER members earn 1.5x base points (rounded down);
               GOLD members earn 2x base points.
  REQ-MBR-004: Negative spend/subtotal is rejected with ValueError.

This module is boundary-value-analysis heaven: every requirement is
made of edges. List the boundary set for each function BEFORE reading
further: for tiers that's {-1, 0, 999, 1000, 4999, 5000}; derive the
sets for shipping and points yourself.

NOTE FOR PRACTICE: contains seeded defects — including one that no
amount of testing-the-code-that-exists will find. Requirements-based
(black-box) thinking catches it; that's the lesson.
"""

from __future__ import annotations

import enum


class Tier(enum.Enum):
    BRONZE = "BRONZE"
    SILVER = "SILVER"
    GOLD = "GOLD"


def tier_for(annual_spend: int) -> Tier:
    if annual_spend < 0:
        raise ValueError(f"spend cannot be negative: {annual_spend}")
    if annual_spend >= 5000:
        return Tier.GOLD
    if annual_spend >= 1000:
        return Tier.SILVER
    return Tier.BRONZE


def ships_free(subtotal_cents: int) -> bool:
    if subtotal_cents < 0:
        raise ValueError(f"subtotal cannot be negative: {subtotal_cents}")
    return subtotal_cents >= 3500


def points_earned(annual_spend: int, order_dollars: int) -> int:
    if order_dollars < 0:
        raise ValueError(f"order cannot be negative: {order_dollars}")
    base = order_dollars // 10
    if tier_for(annual_spend) is Tier.SILVER:
        return int(base * 1.50)
    if tier_for(annual_spend) is Tier.GOLD:
        return base * 2
    return base
