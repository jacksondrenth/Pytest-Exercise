# State Diagram/MC/DC Table

Account State Diagram
ACTIVE                   --1 failed login-->        failed_attempts += 1
failed_attempts == 3     --triggers-->              LOCKED
LOCKED         --[password is valid AND MFA_CODE is valid AND account
not suspended]        ->                     ACTIVE, attempts reset
ACTIVE         --succesful login-->          reset failed_attempts

Arcs that MUST NOT exist
LOCKED    --->     ACTIVE, with failed password
LOCKED    --->     ACTIVE, with failed invalid MFA
LOCKED    --->     ACTIVE, with failed suspended account

LOCKED ---> ACTIVE
SUSPENDED ----> ACTIVE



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