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

from datetime import date, timedelta

import pytest

from shopcore.coupon import Coupon, CouponError, validate

TODAY = date(2026, 8, 28)
FUTURE = date(2027, 8, 28)


# ---------------------------------------------------------------- provided

@pytest.mark.req("REQ-CPN-001", "REQ-CPN-004")
def test_valid_coupon_returns_coupon():
    c = validate("SAVE-1234", 50, FUTURE, TODAY)
    assert isinstance(c, Coupon)
    assert c.percent == 50


@pytest.mark.req("REQ-CPN-001")
def test_wrong_length_rejected():
    with pytest.raises(CouponError, match="9 characters"):
        validate("SAVE-12", 20, FUTURE, TODAY)


# ---------------------------------------------------------------- exercises

@pytest.mark.req("REQ-CPN-001")
def test_wrong_prefix_rejected():
    with pytest.raises(CouponError, match="must start with SAVE-"):
        validate("GIFT-1234", 50, FUTURE, TODAY)


@pytest.mark.req("REQ-CPN-001")
def test_non_digit_suffix_rejected():
    with pytest.raises(CouponError, match="code suffix must be 4 digits"):
        validate("SAVE-12AB", 50, FUTURE, TODAY)


# @pytest.mark.req("REQ-CPN-002")
# def test_percent_below_range_rejected():
#     with pytest.raises(CouponError, match="percent out of range"):
#             validate("SAVE-1234", 0, FUTURE, TODAY)


# @pytest.mark.req("REQ-CPN-002")
# def test_percent_above_range_rejected():
#     """Dead Check"""
#     with pytest.raises(CouponError, match="percent out of range"):
#             validate("SAVE-1234", 51, FUTURE, TODAY)


@pytest.mark.req("REQ-CPN-002")
@pytest.mark.parametrize("percent, ok", [
    (25, True),
    (0, False),
    (1, True),
    (50, True),
    (51, False),
])
def test_percent_boundaries(percent, ok):
    if ok:
        assert validate("SAVE-1234", percent, FUTURE, TODAY).percent == percent
    else:
        with pytest.raises(CouponError, match="out of range"):
            validate("SAVE-1234", percent, FUTURE, TODAY)


# @pytest.mark.req("REQ-CPN-003")
# def test_expires_today_is_still_valid():
#     """TODO: expires_on == today. REQ-CPN-003 says valid THROUGH the
#     expiry date inclusive. Read the operator in the source, predict,
#     run. Classic off-by-one boundary — the everyday twin of the
#     subnet contains() bug."""
#     pytest.skip("exercise: write me")


# @pytest.mark.req("REQ-CPN-003")
# def test_expired_yesterday_rejected():
#     """TODO: expires_on one day before today -> CouponError 'expired'."""
#     pytest.skip("exercise: write me")
@pytest.mark.req("REQ-CPN-003")
@pytest.mark.parametrize("future, today, ok", [
    (TODAY + timedelta(days=1), TODAY, True), # Expires tomorrow
    (TODAY, TODAY, True), # Boundart point
    (TODAY - timedelta(days=1), TODAY, False), # Expired yesterday
])
def test_date_boundaries(date1, date2, ok):
    if ok:
        assert isinstance(validate("SAVE-1234", 50, date1, date2), Coupon)
    else:
        with pytest.raises(CouponError, match="coupon expired"):
            validate("SAVE-1234", 50, date1, date2)