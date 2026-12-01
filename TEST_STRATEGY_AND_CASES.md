# Test strategy
Cover valid PIN, three invalid PINs and 15-minute lock, recipient validation, minimum and maximum boundaries, daily limit, insufficient balance, OTP, concurrent taps, network interruption and decimal precision.

| ID | Preconditions | Steps and data | Expected |
|---|---|---|---|
| TC01 | Valid user, sufficient balance | Login; select valid recipient; enter 9.99, 10, 50000, 50000.01 separately | Reject outside limits; accept boundaries subject to daily limit |
| TC02 | Valid user, sufficient balance | Select recipient; enter 2500.50; rapidly tap Pay Now; complete OTP if prompted | One debit only |
| TC03 | Valid user, sufficient balance | Initiate 2500.50 transfer; interrupt network during submission | Transaction Pending — Do Not Retry; no duplicate debit |
| TC04 | Unlocked account | Enter incorrect PIN three times; retry valid PIN before and after 15 minutes | Locked for 15 minutes; valid PIN works after expiry |

## Hypothetical Jira defect PAY-001
Android 14; Critical/P1. Authenticated user with sufficient balance selects recipient, enters 2500.50 and rapidly double-taps Pay Now. Actual: two identical requests and two debits. Expected: single debit. Suspected cause: missing atomic server idempotency or client submission guard. This is the assignment's hypothetical defect, not an observed execution.
