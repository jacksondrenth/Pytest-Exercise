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
  
## DEF-003: Order at exactly $35.00 does not ship free (boundary off-by-one) (REQ-MBR-002)
- Evidence: test_shipping_boundaries[3500-True] fails; ships_free(3500)
  returns False where REQ-MBR-002 requires True. Adjacent rows pass:
  3499 → False (correct), 3501 → True (correct).
- Requirement: REQ-MBR-002 — orders with a subtotal of $35.00 or more
  shall ship free. Note the units seam: the requirement is stated in
  dollars, the interface takes cents (subtotal_cents), so $35.00 = 3500.
- Root cause: membership.py line 46 — "or more" makes the qualifying
  condition `subtotal_cents >= 3500`, but the implementation returns
  `subtotal_cents > 3500`, excluding the equality case. Exactly one
  input value — the boundary point 3500 — is misclassified; all values
  above and below behave correctly, which is why only boundary-value
  testing at the edge exposes it. Requirement wording ("or more", "at
  least", "inclusive") maps directly onto operator choice, and this is
  where that translation dropped the equality.
- Fix: return condition becomes `return subtotal_cents >= 3500`.
- Regression: test_shipping_boundaries rows {3499: False, 3500: True,
  3501: True} — the 3500 row is the discriminating case.

## Def-004 Points earned system skips silver multiplication rate (REQ_MBR_003)
 - Evidence: test_points_earned_boundaries[Silver_30] AND test_points_earned_boundaries[Silver_40] fails; test_points_earned_boundaries[Silver_30] raises asserts 3 != 4 AND test_points_earned_boundaries[Silver_40] raises asserts 4 != 6 spec requires the latter.
 - Requirement: REQ_MBR_003 - Base points shall equal whole dollars spent // 10. SILVER members shall earn 1.5x base points (rounded down); GOLD members shall earn 2x base points.
 - Root Cause: membership.py lines 49-55 the SILVER branch was never implemented — the requirement's 1.5x rule has no corresponding code path at all. The structural coverage cannot detect it.
 - Fix: Add a catch for Tier.SILVER that returns a 1.5x Multiplier to the base with and int modifier to avoid changing data type to a float.
 - Regression: All pytest.params will be valid.

 ## DEF-005 Invalid logins for locked account (REQ_ACC_003)
 - Evidence: test_mcdc_wrong_password_stays_locked raises, test_mcdc_bad_mfa_stays_locked,
   and test_mcdc_suspended_stays_locked fail from asset True is False, the first test, test_mcdc_wrong_password_stays_locked fails becuase mfa is valid and the account isnt
   suspended, however the other two tests fail because the login had a correct password only.
 - Requirements; REQ_ACC_003 - A LOCKED account shall unlock (ACTIVE, counter reset) only when thepassword is correct AND the MFA code is valid AND the account is not suspended.
 - Root Cause: account.py line [61] "if password_ok or mfa_ok and not self.suspended" has an OR    statement that creates scenarios where either a correct password would always make a LOCKED account into an ACTIVE account OR a valid MFA login/suspended account would create a valid login as long it has a correct password, when all three is need to reactivate a locked account.
 - Fix: change `if password_ok or mfa_ok and not self.suspended` into
 `if password_ok anf mfa_ok and not self.suspended`
 - Regression: All will pass