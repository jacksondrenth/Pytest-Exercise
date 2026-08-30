"""Account login/lockout state machine.

Requirements (see docs/requirements.md):
  REQ-ACC-001: An account starts ACTIVE with 0 failed attempts.
  REQ-ACC-002: A failed login increments the counter; on reaching 3
               failed attempts the account becomes LOCKED.
  REQ-ACC-003: A LOCKED account unlocks (back to ACTIVE, counter
               reset) only when ALL of: the password is correct AND
               the MFA code is valid AND the account is not suspended.
  REQ-ACC-004: A suspended account can never unlock via login;
               only clear_suspension() lifts suspension.
  REQ-ACC-005: A successful login on an ACTIVE account resets the
               failed-attempt counter.
  REQ-ACC-006: Every state transition is logged at INFO with old and
               new state.

Draw the state diagram first (states, arrows, guard conditions), then
write the MC/DC vector table for REQ-ACC-003's three-condition
decision before reading the code body. Then read the code and predict
which vectors the implementation gets wrong.

NOTE FOR PRACTICE: contains a seeded defect. logs/lockout_incident.log
is the matching debugging exercise.
"""

from __future__ import annotations

import enum
import logging

log = logging.getLogger("shopcore.account")


class State(enum.Enum):
    ACTIVE = "ACTIVE"
    LOCKED = "LOCKED"


class Account:
    def __init__(self, username: str) -> None:
        self.username = username
        self.state = State.ACTIVE
        self.failed_attempts = 0
        self.suspended = False

    def _transition(self, new: State) -> None:
        log.info("%s: %s -> %s", self.username, self.state.value, new.value)
        self.state = new

    def login(self, password_ok: bool, mfa_ok: bool) -> bool:
        if self.state == State.ACTIVE:
            if password_ok and mfa_ok and not self.suspended:
                self.failed_attempts = 0
                return True
            self.failed_attempts += 1
            if self.failed_attempts >= 3:
                self._transition(State.LOCKED)
            return False

        # LOCKED: REQ-ACC-003 — unlock needs password AND mfa AND not suspended
        if password_ok and mfa_ok and not self.suspended:
            self.failed_attempts = 0
            self._transition(State.ACTIVE)
            return True
        return False

    def suspend(self) -> None:
        self.suspended = True

    def clear_suspension(self) -> None:
        self.suspended = False
