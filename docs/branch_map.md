 # Branch Map - validate (verification target)
 # Method: condition -> preconditions 
 # (what earlier checks require to survive) -> outcome -> test input
 # Rule: predict every outcome in writing BEFORE running

 # 1. Code Length
 - Condition: len(code) != 9
 - Preconditions: None (First Check)
 - Outcome: CouponError "code must be 9 characters"
 - Test Input: Any number of characters for the code that does not equal 9

 # 2. Code Starting Chars
 - Condition: Code starts with "SAVE-"
 - Preconditions: Code has 9 chars
 - Outcome: CouponError "code must start with "SAVE-"
 - Test Input: Code starts with anything but "SAVE-"

 # 3. Checking are digits
 - Condition: Not digits
 - Preconditions: Code has 9 chars, start with "SAVE-"
 - Outcome: CouponError "code suffix must be 4 digits"
 - Test Input: Codes starts with "SAVE-" follwed 4 non-digit characters

 # 4. Percent Range Check
 - Condition: percent < 1 or percent > 50
 - Preconditions: Code has 9 chars, start with "SAVE-", last chars are digits
 - Outcome: CouponError "percent out of range"
 - Test Input: Code: "SAVE-1234", percent = 0 | 51
 - Dead Check: Everything to the right of OR is dead
 - Prediction: input of 0 will catch, however, 51 will not due to dead check

 # 5. Coupon Expiration
 - Condition: Today is after expiration
 - Preconditions: Code has 9 chars, start with "SAVE-", last chars are digits,
 percent is between 1 and 50 inclusive
 - Outcome: CouponError "coupon expired"
 - Test Input: Code: "SAVE-1234", percent = 50, expires on = 08-23-2026, today = 08-26-2026
 - Test Input 2: "SAVE-1234", percent = 50, expires on = 08-26-2026, today = 08-26-2026
    - This is deliberate as this should pass
 - Off by one error: Captures expiration on day of
 - Prediction: Test Input one will catch, Test Input 2 will also catch when it should not

 # 6. Happy Path
 - Test Input: Test Input: Code: "SAVE-1234", percent = 50, expires on = 08-26-2027, today = 08-26-2026
 - Outcome: code="SAVE-1234", percent=50, expires_on=08-26-2027