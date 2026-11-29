# Kafka multi-cluster topic/partition drift — practical acceptance criteria

**Current workplace-inspired task; use fake identifiers and API responses in this public repository.**

## Definitions
- Inventory key: normalized **topic name plus market/region or expected cluster scope**, as defined by approved mapping.
- Values: partition count (integer), optionally replication factor and retention.
- Reference: baseline or expected manifest, **not necessarily an arbitrary cluster**. Market-specific topics can be validly absent.
- Difference states: MATCH, PARTITION_MISMATCH, MISSING_EXPECTED, UNEXPECTED, UNKNOWN_CLUSTER/API_FAILURE, INVALID_CONFIG.

## Synthetic records
```json
[
 {"cluster":"cluster-a","region":"region-1","topic":"picking-events","partitions":12},
 {"cluster":"cluster-b","region":"region-1","topic":"picking-events","partitions":12},
 {"cluster":"cluster-c","region":"region-1","topic":"picking-events","partitions":8},
 {"cluster":"cluster-a","region":"region-1","topic":"dispatch-events","partitions":6},
 {"cluster":"cluster-b","region":"region-1","topic":"dispatch-events","partitions":6}
]
```
With an explicit expectation of both topics in all three clusters, picking is mismatched in cluster-c, dispatch missing in cluster-c. Without that expectation, absence may be legitimate; do not invent it.

## Core steps
1. Normalize API response, including `config` as a nested JSON **string** when present; validate `numberOfPartitions` as a nonnegative/positive integer per platform contract.
2. Build a dict keyed by cluster/topic/region, avoiding accidental collision across regions.
3. Reconcile against expected clusters/topics and produce a stable sorted report.
4. Include API collection success/failure on every cluster. Network failures should **not** silently produce a missing topic.
5. Export JSON/CSV using the standard `csv` library; explicit header names and quote handling.
6. Add timeouts, bounded parallelism, auth controls, retry/backoff, pagination when actual API requires it.
7. Test empty, duplicate, malformed, non-integer partitions, partial outages, extra topics and market-specific exceptions.

## Suggested project stages
- Step 1: pure Python `normalize_record` function written independently.
- Step 2: compare topic maps via dictionaries/sets; state O(n) expected lookup versus pairwise O(n²).
- Step 3: fixture-based tests and JSON/CSV writer.
- Step 4: authorized API adapter and reliability guards.
- Step 5: optional lightweight HTML/API report and DR post-validation integration.

Do not commit real endpoints, topic inventories, cluster IDs, bearer tokens or confidential configs.
