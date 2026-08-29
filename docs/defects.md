## DEF-001: Upper percent bound not enforced (REQ-CPN-002)
 - Evidence: test_percent_boundaries[51-False] fails DID NOT RAISE;
   validate("SAVE-1234", 51, ...)  returns Coupon(percent=51).
 - Requirement: REQ-CPN-002 - percent 1..50 inclusive; 51 must be rejected.
 - Root Cause: coupon.py line 50 - `percent <= is False` chains to
   `(percent <= 50) and (50 is False)`; `50 is False` is always False,
   so the entire clause right of `or` is dead. Only `percent < 1 is live.
- Fix: replace condition with `percent <  1 or percent > 50`.
- Regression: test_percent_boundaries rows {0,1,50,51}.

## DEF-002: Coupon wrongly rejected on its expiry date (boundary off-by-one) (REQ-CPN-003)
- Evidence: test_date_boundaries[expires-today-boundary] fails;
  validate("SAVE-1234", 50, TODAY, TODAY) raises
  CouponError("coupon expired on 2026-08-28") where the spec requires
  a Coupon to be returned.
- Requirement: REQ-CPN-003 — a coupon shall be valid through its
  expiry date inclusive: usable when today is on or before expires_on.
- Root cause: coupon.py line 53 — the reject condition must be the
  strict negation of "valid when today <= expires_on", i.e.
  `expires_on < today`; the implementation uses `expires_on <= today`,
  keeping the equality on the wrong side of the negation. Exactly one
  input value — the boundary point expires_on == today — is
  misclassified; all interior dates behave correctly, which is why
  only boundary-value testing exposes it.
- Fix: reject condition becomes `expires_on < today`.
- Regression: test_date_boundaries rows {expires-tomorrow: valid,
  expires-today: valid, expired-yesterday: rejected}.
  
## DEF-003 Free shipping rejected at free shipping amount (boundary off-by-one) (REQ_MBR_002)
 - Evidence: test_shipping_boundaries[3500-True] fails;
   ships_free(3500) raises assert False is True where the spec requires a True
   statement for free shipping.
 - Requirement: REQ_MBR_002 - Orders with a subtotal of $35.00 or more shall
   ship free.
 - Root Cause: membership.py line 46 - the reject conditions must be the strict
   negation of "3500 cents < 3500", i.e. `subtotal_cents <= 3500`; the
   the implementation uses `subtotal_cents < 3500`, keeping the equality on the
   wrong side of the negation. Exactly one input value - the boundary point
   subtotal_cents == 3500 - is misclassified; all interior dates behave
   correctly which is why only boundary set testing exposes it.
 - Fix: return condition becomes `return subtotal_cents >= 3500`
 - Regression: test_shipping_boundaries rows {0: rejected, 3499: rejected, 3500: valid, 3501: valid}

