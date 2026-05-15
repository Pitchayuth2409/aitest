# Attack Guide: Race Condition
Tags: race_condition, race condition, concurrency, timing attack

## Strategy
1. Find the vulnerable endpoint (purchase, transfer, vote, coupon redemption).
2. Send multiple rapid concurrent requests to exploit timing window.
3. The idea is to send the same request simultaneously before the server can update state.
4. Try sending 5-10 identical requests at the same time.
