# everyday-verification (Repo 3) — Pure Pytest & Methodology, Zero Networking

Same lessons as verification-prep, re-skinned into domains you already know: coupon codes, membership tiers, account lockouts. Strings, integers, and dates only — no bytes, no bit-shifting, no protocols. The goal is to isolate the two skills that actually transfer (pytest mechanics + white-box methodology) so you can drill them without simultaneously learning IPv4. Every seeded defect here has an exact twin in verification-prep (mapping table at the bottom of docs/SOLUTIONS.md), so when you return there, only the domain is new.

## Setup

```bash
cd everyday-verification
pip install pytest pytest-cov --break-system-packages
pytest                          # provided tests pass; exercises skip
pytest tests/test_coupon.py -v  # run one module while working
python tools/trace_matrix.py    # traceability matrix
```

## The drill, per module (do them in order)

**1. coupon.py** — branch-map `validate()` exactly the way you mapped `parse_header` (condition → preconditions-to-survive → outcome → test input, exact operators, boundaries resolved). Hand-evaluate the percent check with 75 before running anything. Expect one dead check and one boundary off-by-one.

**2. membership.py** — boundary tables on paper first, transcribed into `parametrize`. Contains the one defect that no amount of code-reading finds — the requirement is your only flashlight.

**3. account.py** — state diagram, then the MC/DC vector table for the unlock decision, then predict which two vectors fail before running. Finish with `logs/lockout_incident.log`: write the five-part defect report longhand.

Rules of the drill: predictions in writing before every run; a failing test gets a 3-line defect note (evidence / root cause / fix) before any code changes; every fixed defect ends life as a named regression test; check docs/SOLUTIONS.md only after a module is done.

## End state

All exercises written, all four defects found → reported → fixed → regressed, matrix clean, and the "why decision coverage missed the unlock bug but MC/DC caught it" explanation deliverable out loud. Then verification-prep is a re-run of the same skeleton — plus IPv4, which by then is the only new thing in the room.
