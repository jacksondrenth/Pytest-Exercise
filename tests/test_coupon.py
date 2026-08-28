"""Verification tests for coupon.py.

THE DRILL (same as header.py, friendlier domain):
  1. Branch-map validate(): condition -> preconditions -> outcome ->
     test input, with exact operators and boundaries resolved.
  2. Hand-evaluate the percent check with percent=75. Write down the
     step-by-step result BEFORE running anything.
  3. Write the tests below, predicting each outcome in a comment.
  4. When a test fails against the code, write the 3-line defect note
     (evidence / root cause / fix) before touching the code.

Notice the `today` parameter: time is INJECTED, so tests just pass
dates — no clock mocking needed. That's the "seam" idea you'll meet
again in Repo 2's Station D.
"""

from datetime import date

import pytest

from shopcore.coupon import Coupon, CouponError, validate

TODAY = date(2026, 8, 28)
FUTURE = date(2026, 12, 31)


# ---------------------------------------------------------------- provided

@pytest.mark.req("REQ-CPN-001", "REQ-CPN-004")
def test_valid_coupon_returns_coupon():
    c = validate("SAVE-1234", 20, FUTURE, TODAY)
    assert isinstance(c, Coupon)
    assert c.percent == 20


@pytest.mark.req("REQ-CPN-001")
def test_wrong_length_rejected():
    with pytest.raises(CouponError, match="9 characters"):
        validate("SAVE-12", 20, FUTURE, TODAY)


# ---------------------------------------------------------------- exercises

@pytest.mark.req("REQ-CPN-001")
def test_wrong_prefix_rejected():
    """TODO: 9 characters, wrong prefix (e.g. "GIFT-1234").
    Why must it be 9 characters? Trace which check fires first if it
    isn't — same 'survive the earlier checks' reasoning as the
    version-nibble test."""
    pytest.skip("exercise: write me")


@pytest.mark.req("REQ-CPN-001")
def test_non_digit_suffix_rejected():
    """TODO: right length, right prefix, letters in the suffix
    ("SAVE-12AB"). Single-fault principle: everything else valid."""
    pytest.skip("exercise: write me")


@pytest.mark.req("REQ-CPN-002")
def test_percent_below_range_rejected():
    """TODO: percent=0. Predict first: which half of the range check
    is doing the work?"""
    pytest.skip("exercise: write me")


@pytest.mark.req("REQ-CPN-002")
def test_percent_above_range_rejected():
    """TODO: percent=75 — spec says reject. Before running,
    hand-evaluate the actual condition in the source with 75, one
    operator at a time (comparison chaining + precedence — you have
    done exactly this once before). Predict pass or fail. If it
    fails: which error DOES surface, and why? Defect note, then fix,
    then this becomes the regression test."""
    pytest.skip("exercise: write me")


@pytest.mark.req("REQ-CPN-002")
@pytest.mark.parametrize("percent, ok", [
    # TODO: boundary set for "1 to 50 inclusive". Fill in the four
    # boundary rows {0, 1, 50, 51} with expected ok True/False, then
    # make the test body assert accordingly. Delete this placeholder.
    (25, True),
])
def test_percent_boundaries(percent, ok):
    if ok:
        assert validate("SAVE-1234", percent, FUTURE, TODAY).percent == percent
    else:
        with pytest.raises(CouponError, match="out of range"):
            validate("SAVE-1234", percent, FUTURE, TODAY)


@pytest.mark.req("REQ-CPN-003")
def test_expires_today_is_still_valid():
    """TODO: expires_on == today. REQ-CPN-003 says valid THROUGH the
    expiry date inclusive. Read the operator in the source, predict,
    run. Classic off-by-one boundary — the everyday twin of the
    subnet contains() bug."""
    pytest.skip("exercise: write me")


@pytest.mark.req("REQ-CPN-003")
def test_expired_yesterday_rejected():
    """TODO: expires_on one day before today -> CouponError 'expired'."""
    pytest.skip("exercise: write me")
