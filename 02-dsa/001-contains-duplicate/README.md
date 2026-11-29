# DSA 001 — Contains Duplicate (completed)

**Score: 19/25:** brute-force 8/10; set 9.5/10; Big-O/distributed explanation 1.5/5. Do not double-count with the Day 1 73.5/100.

## Problem
Given a list of order-event IDs, return Boolean True if any ID occurs more than once, else False. Examples: `[1001,1002,1001] → True`; `[1001,1002] → False`; `[] → False`.

## Approaches
1. Pairwise nested loops: O(n²) time, O(1) auxiliary memory.
2. Maintain a `seen` set: expected O(n) time, O(n) auxiliary memory; membership tested before adding.
3. Sorting: typically O(n log n), with mutation/space trade-offs depending on algorithm.

See [reference_solution.py](reference_solution.py) and [student-attempts.md](student-attempts.md).

## Senior SRE extension
In-process memory is neither shared across Kubernetes pods nor durable across restart. Event processing needs well-defined IDs, durable atomic idempotency and robust crash recovery. For DB-backed business effects, consider a unique idempotency key in the same transaction as the effect; offset management after durable commit. Don't claim a local set or Redis TTL alone gives end-to-end exactly-once results.
