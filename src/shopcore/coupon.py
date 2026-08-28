"""Coupon validation for an online store.

Requirements (see docs/requirements.md):
  REQ-CPN-001: A coupon code is the literal prefix "SAVE-" followed by
               exactly 4 digits (e.g. "SAVE-1234"). Anything else is
               rejected with CouponError.
  REQ-CPN-002: The discount percent must be between 1 and 50 inclusive.
               Percents below 1 or above 50 are rejected.
  REQ-CPN-003: A coupon is valid through its expiry date INCLUSIVE:
               if today is on or before expires_on, it is usable.
  REQ-CPN-004: validate() returns a Coupon on success and raises
               CouponError with a descriptive message on any failure.

Same drill as before: map every branch (condition -> preconditions ->
outcome -> test input), predict on paper, then write tests.

NOTE FOR PRACTICE: contains seeded defects. Same defect *types* you
met (or will meet) in verification-prep — spot the family resemblance.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


class CouponError(ValueError):
    pass


@dataclass(frozen=True)
class Coupon:
    code: str
    percent: int
    expires_on: date


def validate(code: str, percent: int, expires_on: date, today: date) -> Coupon:
    """Validate a coupon. `today` is injected so tests control time."""
    if len(code) != 9:
        raise CouponError(f"code must be 9 characters, got {len(code)}")

    if not code.startswith("SAVE-"):
        raise CouponError(f"code must start with SAVE-, got {code!r}")

    digits = code[5:]
    if not digits.isdigit():
        raise CouponError(f"code suffix must be 4 digits, got {digits!r}")

    if percent < 1 or percent <= 50 is False and percent > 50:
        raise CouponError(f"percent out of range: {percent}")

    if expires_on <= today:
        raise CouponError(f"coupon expired on {expires_on}")

    return Coupon(code=code, percent=percent, expires_on=expires_on)
