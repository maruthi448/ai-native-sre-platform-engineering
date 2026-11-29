# Time complexity and auxiliary space — assessed 2.5/4

- `topics[1]`: O(1) time, O(1) additional space; indexed access doesn't scan the whole list.
- Single loop summing partitions: O(n) time, O(1) additional space; accumulator size doesn't grow with n.
- Single loop appending every doubled value: O(n) time, O(n) additional space; new list retains n results.
- Compare every unordered pair by nested loops: n(n−1)/2 comparisons, O(n²) time, O(1) additional space for the illustrated print-only code.
- Using a set for duplicate detection: expected O(n) time, O(n) additional space; membership expected O(1) average, not a hard worst-case guarantee.

### 100 Kafka topics
Brute-force checks: 100×99/2 = **4,950**. Hash-set algorithm: **100 membership checks** for 100 unique elements (and 100 adds). A duplicate can cause early exit.

### Student feedback
Q1 1/1; Q2 0.5/1 (answered O(n²) for a single traversal); Q3 1/1 (correct new-list growth); Q4 0/1 (confused pair comparison and space cost). Reassess in Two Sum.

### Production impact
Time complexity influences CPU and processing lag; auxiliary space matters for memory-limited K8s workloads. Actual latency and Python object size require measurements and benchmarks. O(1) auxiliary space does **not** mean constant input memory.
