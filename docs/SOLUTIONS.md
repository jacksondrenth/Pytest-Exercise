# SOLUTIONS — everyday-verification (check AFTER attempting)

Four seeded defects. Each maps one-to-one to a verification-prep defect — the "twin" column is the point: same defect class, different clothes.

## 1. coupon.py — dead upper-bound percent check (REQ-CPN-002)
Twin of: header.py's unreachable IHL check.

`if percent < 1 or percent <= 50 is False and percent > 50:` — comparison chaining makes the middle piece `(percent <= 50) and (50 is False)`, and `50 is False` is False always, so everything right of the `or` is dead. Only `percent < 1` is live: percent=75 sails through and validate() happily returns a 75%-off coupon. Hand-evaluation with 75: `75 < 1` False → right side → `75 <= 50` False → chain short-circuits False → no raise. Which error surfaces instead in the exercise test? None — the function *returns*, so `pytest.raises` reports DID NOT RAISE, which is itself the evidence line for the defect note. Fix: `if percent < 1 or percent > 50:`. Boundary table {0:reject, 1:accept, 50:accept, 51:reject} becomes the regression.

## 2. coupon.py — expiry boundary off-by-one (REQ-CPN-003)
Twin of: subnet.py contains() strict-inequality bug.

Spec: valid *through* expires_on inclusive. Code: `if expires_on <= today: raise` — rejects a coupon *on* its expiry date. Exactly one calendar day of wrongness, which is why interior-date tests all pass and only the boundary test catches it. Fix: `if expires_on < today:`. Note the translation discipline: "valid through the date inclusive" → the reject condition must be strictly-before-today. Requirements words map to operators; that mapping is where off-by-ones breed.

## 3. membership.py — free shipping boundary + missing silver branch
Twins of: contains() boundary bug + the /31-/32 missing special case.

(a) `subtotal_cents > 3500` vs spec "$35.00 or more" → exactly $35.00 pays shipping. Fix: `>=`. (b) points_earned() has GOLD 2x and... no SILVER case at all — silver falls through to base. 100% branch coverage of the written code never blinks, because the 1.5x branch doesn't exist to cover. Only REQ-MBR-003 testing finds it. Fix: `if tier is Tier.SILVER: return base * 3 // 2` (floor via integer math — and the rounding regression test pins $30-order → base 3 → 4 points). This is your cleanest tell-it-in-an-interview example of why requirements-based testing and structural coverage are complements, not competitors.

## 4. account.py — unlock precedence bug (REQ-ACC-003)
Twin of: link.py's UP-condition bug. Identical operator shape.

`if password_ok or mfa_ok and not self.suspended:` parses as `password_ok or (mfa_ok and not suspended)` — a correct password alone unlocks, bypassing MFA. The incident log shows it: 02:47:19,502 records password match + MFA FAILED, and line ,503 shows LOCKED → ACTIVE anyway. (Why the WARN alone isn't evidence: attempting a login on a locked account is *allowed* behavior — the defect is only proven by the transition that follows.) MC/DC vectors (T,F,T) and, for the suspended case, (T,T,F) both fail under the bug; (F,T,T) passes. Decision coverage with (T,T,T)/(F,F,F) misses it completely — the paragraph to rehearse out loud. Fix: `password_ok and mfa_ok and not self.suspended`. Requirement violated: REQ-ACC-003 (and REQ-ACC-004 in the suspended variant).

## The mapping table (for your return trip to Repo 1)

| Lesson | Here (everyday) | There (verification-prep) |
|---|---|---|
| Dead check via chaining | coupon percent | header IHL |
| Boundary off-by-one | coupon expiry, shipping $35 | subnet contains() |
| Missing branch (black-box only) | silver 1.5x | /31 and /32 hosts |
| MC/DC precedence bug | account unlock | link UP condition |
| Log-driven defect report | lockout incident | duplex incident |

When you go back, skip nothing — redo the full drill. Same skeleton on harder domain material is exactly how the skill becomes portable.
