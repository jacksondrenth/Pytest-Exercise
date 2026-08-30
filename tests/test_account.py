"""Verification tests for account.py — state machines and MC/DC.

REQ-ACC-003's unlock decision has three conditions:
    A = password_ok, B = mfa_ok, C = not suspended
    intended decision: A and B and C

Write the 4-vector MC/DC table on paper first:
    (T,T,T) -> unlock          baseline
    (F,T,T) -> stay locked     A flips outcome alone
    (T,F,T) -> stay locked     B flips outcome alone
    (T,T,F) -> stay locked     C flips outcome alone

Then read login()'s LOCKED branch, predict which vectors the
implementation gets wrong, and write the four tests. Two of them
should fail — work out WHICH two from the operator precedence before
running, and confirm. Then explain (out loud, actually out loud) why
the pair (all-true, all-false) — which gives 100% decision coverage —
misses this defect entirely. That explanation is the single most
valuable paragraph of your interview prep.
"""

import logging

import pytest

from shopcore.account import Account, State


def locked_account() -> Account:
    a = Account("jackson")
    for _ in range(3):
        a.login(password_ok=False, mfa_ok=False)
    assert a.state == State.LOCKED
    return a


# ---------------------------------------------------------------- provided

@pytest.mark.req("REQ-ACC-001")
def test_starts_active_with_zero_failures():
    a = Account("jackson")
    assert a.state == State.ACTIVE and a.failed_attempts == 0


@pytest.mark.req("REQ-ACC-002")
def test_three_failures_lock():
    assert locked_account().state == State.LOCKED


@pytest.mark.req("REQ-ACC-003")
def test_mcdc_all_true_unlocks():
    a = locked_account()
    assert a.login(password_ok=True, mfa_ok=True) is True
    assert a.state == State.ACTIVE and a.failed_attempts == 0


# ---------------------------------------------------------------- exercises

@pytest.mark.req("REQ-ACC-003")
def test_mcdc_wrong_password_stays_locked():
    """TODO: vector (F,T,T). Predict from the source first."""
    a = locked_account()
    assert a.login(password_ok=False, mfa_ok=True) is False
    assert a.state == State.LOCKED and a.failed_attempts == 3


@pytest.mark.req("REQ-ACC-003")
def test_mcdc_bad_mfa_stays_locked():
    """TODO: vector (T,F,T)."""
    a = locked_account()
    assert a.login(password_ok=True, mfa_ok=False) is False
    assert a.state == State.LOCKED and a.failed_attempts == 3




@pytest.mark.req("REQ-ACC-003", "REQ-ACC-004")
def test_mcdc_suspended_stays_locked():
    """TODO: vector (T,T,F) — suspend() first, then perfect
    credentials. Spec: must NOT unlock."""
    a = locked_account()
    a.suspended = True
    
    assert a.login(password_ok=True, mfa_ok=True) is False
    assert a.state == State.LOCKED and a.failed_attempts == 3



@pytest.mark.req("REQ-ACC-002")
def test_lock_boundary_second_failure_does_not_lock():
    """TODO: exactly 2 failures -> still ACTIVE; the 3rd locks.
    Boundary testing applied to a counter instead of a range."""
    a = Account("jackson")
    for _ in range(2):
        a.login(password_ok=False, mfa_ok=False)
    assert a.state == State.ACTIVE


@pytest.mark.req("REQ-ACC-005")
def test_success_resets_counter():
    """TODO: 2 failures then a good ACTIVE login -> counter back
    to 0 (verify by needing 3 MORE failures to lock)."""
    a = Account("jackson")
    for _ in range(2):
        a.login(password_ok=False, mfa_ok=False)
    a.login(password_ok=True, mfa_ok=True)
    assert a.failed_attempts == 0 


@pytest.mark.req("REQ-ACC-006")
def test_transitions_are_logged(caplog):
    caplog.set_level(logging.INFO)

    """TODO: caplog at INFO; drive ACTIVE -> LOCKED -> ACTIVE and
    assert both transitions appear in caplog.text."""
    # starts unlocked
    a = Account("jackson")
    #lock account
    for _ in range(3):
        a.login(password_ok=False, mfa_ok=False)

    #unlock account
    a.login(password_ok=True, mfa_ok=True)

    #print(caplog.text)

    assert "ACTIVE -> LOCKED" in caplog.text
    assert "LOCKED -> ACTIVE" in caplog.text