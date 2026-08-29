# Boundary Set - tier_for, ships_free, points_earned
# Method: Value -> Expected output, spec-derived

tier_for
-----------------------------------------
-1       -> ValueError        REQ-MBR-004
0        -> Bronze            REQ-MBR-001
999      -> Bronze
1000     -> Silver
4999     -> Silver
5000     -> Gold

ships_free
-----------------------------------------
-1       -> ValueError        REQ-MBR-004
0        -> False             REQ-MBR-002
3499     -> False
3500     -> True
3501     -> True

points_earned
-----------------------------------------
order_dollars | Base | Silver (1.5x, floor) | Gold (2x) REQ-MBR-003
0             |  0   |  0                   |  0
9             |  0   |  0                   |  0        ← last step-0 value
10            |  1   |  1   (1.5→floor)     |  2        ← first step-1 value
30            |  3   |  4   (4.5→floor)     |  6        ← odd base: pins rounding
40            |  4   |  6   (6.0, exact)    |  8        ← even base: contrast row
-1            |  ValueError                              REQ-MBR-004