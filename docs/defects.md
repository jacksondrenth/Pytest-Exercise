## DEF-001: Upper percent bound not enforced (REQ-CPN-002)
 - Evidence: test_percent_boundaries[51-False] fails DID NOT RAISE;
   validate("SAVE-1234", 51, ...)  returns Coupon(percent=51).
 - Requirement: REQ-CPN-002 - percent 1..50 inclusive; 51 must be rejected.
 - Root Cause: coupon.py line NN - `percent <= is False` chains to
   `(percent <= 50) and (50 is False)`; `50 is False` is always False,
   so the entire clause right of `or` is dead. Only `percent < 1 is live.
- Fix: replace condition with `percent <  1 or percent > 50`.
- Regression: test_percent_bonudaries rows {0,1,50,51}.