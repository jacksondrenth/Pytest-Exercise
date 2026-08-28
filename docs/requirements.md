# Software Requirements — shopcore

Every requirement maps to at least one test; every test carries `@pytest.mark.req(...)`. Generate the matrix with `python tools/trace_matrix.py`.

## Coupons (coupon.py)

- **REQ-CPN-001** — A coupon code shall be the literal prefix "SAVE-" followed by exactly 4 digits. All other codes are rejected with CouponError.
- **REQ-CPN-002** — The discount percent shall be between 1 and 50 inclusive; values outside that range are rejected.
- **REQ-CPN-003** — A coupon shall be valid through its expiry date inclusive: it is usable when today is on or before expires_on.
- **REQ-CPN-004** — validate() shall return a Coupon on success and raise CouponError with a descriptive message on any failure.

## Membership (membership.py)

- **REQ-MBR-001** — Tier shall be determined by annual spend in dollars: BRONZE 0–999, SILVER 1000–4999, GOLD 5000 and up.
- **REQ-MBR-002** — Orders with a subtotal of $35.00 or more shall ship free.
- **REQ-MBR-003** — Base points shall equal whole dollars spent // 10. SILVER members shall earn 1.5x base points (rounded down); GOLD members shall earn 2x base points.
- **REQ-MBR-004** — Negative spend or subtotal shall be rejected with ValueError.

## Accounts (account.py)

- **REQ-ACC-001** — An account shall start ACTIVE with 0 failed attempts.
- **REQ-ACC-002** — A failed login shall increment the counter; on reaching 3 failed attempts the account shall become LOCKED.
- **REQ-ACC-003** — A LOCKED account shall unlock (ACTIVE, counter reset) only when the password is correct AND the MFA code is valid AND the account is not suspended.
- **REQ-ACC-004** — A suspended account shall never unlock via login; only clear_suspension() lifts suspension.
- **REQ-ACC-005** — A successful login on an ACTIVE account shall reset the failed-attempt counter.
- **REQ-ACC-006** — Every state transition shall be logged at INFO with old and new state.
