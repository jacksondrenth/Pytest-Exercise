# State Diagram/MC/DC Table

Account State Diagram
ACTIVE --login_fail [attempts < 2]--> ACTIVE   (attempts += 1)     ← self-loop
ACTIVE --login_fail [attempts == 2]--> LOCKED  (attempts = 3)      ← threshold arc
ACTIVE --login_success--> ACTIVE               (attempts = 0)      ← self-loop, REQ-ACC-005
LOCKED --login [A and B and C]--> ACTIVE       (attempts = 0)      ← REQ-ACC-003

Arcs that MUST NOT exist
LOCKED    --->     ACTIVE, with failed password
LOCKED    --->     ACTIVE, with failed invalid MFA
LOCKED    --->     ACTIVE, with failed suspended account

gap note: there is a gap in the requriements, no requirement specifies the credential rule for login on an ACTIVE account, my assumption is both password & mfa to login, since it is
strange to only have mfa for account recovery.
gap note 2: failed_attempts doesn't specify if it matters to go past three,
by assumption, it shouldn't matter, since three locks the accont

MC/DC
A = Correct password
B = MFA code is valid
C = Account is not suspended
-----------------------------------
#   A    B    C    Expected                    Demonstrates
1   T    T    T    Unlock, Counter Reset       Baseline
2   F    T    T    Stays Locked                A Alone Flips it
3   T    F    T    Stays Locked                B Alone Flips it
4   T    T    F    Stays Locked                C Alone Flips it
Prediction:
 - baseline will be as expected
 - #2 will activate the account even with a failed password
 - with 3 & 4 the account would become active as long as the password is correct
 - if state is active, suspended wont get through, but if it is locked, suspended
 will get through as long as password is correct