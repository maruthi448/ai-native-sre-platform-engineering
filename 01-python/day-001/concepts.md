# Day 1 — Core concepts quick recall

## Types, conversions, strings
```python
cpu_text = "87.5%"
cpu_number = float(cpu_text.replace("%", ""))  # 87.5
print("kubernetes"[-3:])  # tes
print(17 // 5)            # 3
```
Python is dynamically and strongly typed: `"85" > 80` raises TypeError. `int("12.5")` raises ValueError; `float("12.5")` works.

## Conditional boundaries
- **Exceeds** threshold: `value > threshold`.
- **Reaches or exceeds**: `value >= threshold`.
- Test just below, at and just above; e.g. 79.99 / 80 / 80.01.

## Boolean logic
```python
critical = status_code >= 500 or latency_ms > 1000
```
Use `or` when **either** server error or excessive latency is sufficient.

## Returns
`return` stops function execution and gives a reusable value to the caller. No explicit return produces `None`, which is different from the Boolean `False`.

## References
```python
a = [1, 2, 3]
b = a
b.append(4)
assert a == [1, 2, 3, 4]
```
`b = a` creates a second reference, not a copy.

## Sets and complexity
`set([1001,1002,1001])` has **two** unique IDs. Brute-force pair checks O(n²) time/O(1) additional space. Hash-set duplicate detection expected O(n) time/O(n) additional space.

## Distributed idempotency reminder
A set in one Python process/pod cannot protect other pods and vanishes at restart. For durable deduplication, choose a shared, atomic idempotency mechanism appropriate to the side effect (e.g. a database uniqueness constraint and transaction), handle replay/rebalances and commit offsets after durable processing. A cache with TTL by itself does not guarantee durable exactly-once effects.
