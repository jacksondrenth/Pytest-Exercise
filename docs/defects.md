## DEF-001: Upper percent bound not enforced (REQ-CPN-002)
 - Evidence: test_percent_boundaries[51-False] fails DID NOT RAISE;
   validate("SAVE-1234", 51, ...)  returns Coupon(percent=51).
 - Requirement: REQ-CPN-002 - percent 1..50 inclusive; 51 must be rejected.
 - Root Cause: coupon.py line 50 - `percent <= is False` chains to
   `(percent <= 50) and (50 is False)`; `50 is False` is always False,
   so the entire clause right of `or` is dead. Only `percent < 1 is live.
- Fix: replace condition with `percent <  1 or percent > 50`.
- Regression: test_percent_boundaries rows {0,1,50,51}.

## DEF-002: Today expiration date is enforeced (REQ-CPN-003)
 - Evidence_ test_date_boundaries[date11-date21-True] fails shopecore.coupon.CouponeError: coupon expired on 2026-08-28; validate("SAVE-1234", 50, TODAY, TODAY) returns CouponError.
 - Requirement: REQ-CPN-003 - A coupon shall be valid through its expiry date inclusive: it is usable when today is on or before expires_on.
 - Root Cause: Coupon.py line 53 - `if expires_on <= today` catches when expires_on == today, this catches when the coupon expires today.
 - Fix: remove `=` from `if expires_on <= today`.