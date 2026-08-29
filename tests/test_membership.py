"""Verification tests for membership.py — boundary value analysis.

Everything here is edges. Write the boundary set for each function on
paper first, then transcribe into parametrize tables. One of the
defects in this module CANNOT be found by reading the code and
covering its branches — only by testing what the REQUIREMENT says.
Notice which one, and remember the feeling: that's the black-box half
of the both-kinds-matter argument.
"""

import pytest

from shopcore.membership import Tier, points_earned, ships_free, tier_for


# ---------------------------------------------------------------- provided

@pytest.mark.req("REQ-MBR-001")
def test_typical_silver():
    assert tier_for(2500) is Tier.SILVER


@pytest.mark.req("REQ-MBR-004")
def test_negative_spend_rejected():
    with pytest.raises(ValueError, match="negative"):
        tier_for(-1)

@pytest.mark.req("REQ-MBR-004")
def test_negative_ship_rejected():
    with pytest.raises(ValueError, match="negative"):
        ships_free(-1)

@pytest.mark.req("REQ-MBR-004")
def test_negative_points_rejected():
    with pytest.raises(ValueError, match="negative"):
        points_earned(-1, 1000)


# ---------------------------------------------------------------- exercises

@pytest.mark.req("REQ-MBR-001")
@pytest.mark.parametrize("spend, tier", [
    (0, Tier.BRONZE),
    (999, Tier.BRONZE),
    (1000, Tier.SILVER),
    (4999, Tier.SILVER),
    (5000, Tier.GOLD),
    (5001, Tier.GOLD),
])
def test_tier_boundaries(spend, tier):
    assert tier_for(spend) is tier

@pytest.mark.req("REQ-MBR-002")
@pytest.mark.parametrize("cents, free", [
    (0, False),
    (3499, False),
    (3500, True),
    (3501, True),
])
def test_shipping_boundaries(cents, free):
    assert ships_free(cents) is free


# @pytest.mark.req("REQ-MBR-003")
# def test_gold_earns_double():
#     """TODO: gold-level spend, order of $100 -> 20 points."""
#     pytest.skip("exercise: write me")


# @pytest.mark.req("REQ-MBR-003")
# def test_silver_earns_one_point_five_x():
#     """TODO: silver-level spend, order of $100 -> spec says 15 points.
#     Read points_earned() carefully: is there ANY code path that gives
#     silver 1.5x? What does the function return instead? This is the
#     missing-branch defect: branch coverage of the existing code can
#     hit 100% and never notice, because you can't cover a branch that
#     was never written. Only the requirement flags it. Write the
#     defect note framing it exactly that way."""
#     pytest.skip("exercise: write me")


# @pytest.mark.req("REQ-MBR-003")
# def test_points_rounding_floor():
#     """TODO: pick an order amount where 1.5x produces a half-point
#     (e.g. $30 base 3 -> 4.5) and pin the 'rounded down' rule from the
#     spec. Only writable after the silver fix — a regression test that
#     locks in the rounding decision."""
#     pytest.skip("exercise: write me (after fix)")

@pytest.mark.req("REQ-MBR-003")
@pytest.mark.parametrize("annual_spend, order_dollars, points", [
    pytest.param(         0,              0,                 0, id="Bronze_0"),
    pytest.param(         0,              9,                 0, id="Bronze_9"),
    pytest.param(         0,              10,                1, id="Bronze_10"),
    pytest.param(         0,              30,                3, id="Bronze_30"),
    pytest.param(         0,              40,                4, id="Bronze_40"),
    pytest.param(         2500,           0,                 0, id="Silver_0"),
    pytest.param(         2500,           9,                 0, id="Silver_9"),
    pytest.param(         2500,           10,                1, id="Silver_10"),
    pytest.param(         2500,           30,                4, id="Silver_30"),
    pytest.param(         2500,           40,                6, id="Silver_40"),
    pytest.param(         7000,           0,                 0, id="Gold_0"),
    pytest.param(         7000,           9,                 0, id="Gold_9"),
    pytest.param(         7000,           10,                2, id="Gold_10"),
    pytest.param(         7000,           30,                6, id="Gold_30"),
    pytest.param(         7000,           40,                8, id="Gold_40"),
])
def test_points_earned_boundaries(annual_spend, order_dollars, points):
    assert points_earned(annual_spend, order_dollars) == points