# Student attempt record — DSA 001

The entire original brute-force submission is not accessible as verbatim source in this context; its errors and score are retained without fabricating code.

Brute force: three attempts, final assessed **8/10**. Earlier returns were IDs or None rather than strict Boolean; corrected reference shown only after attempts.

Hash set — initial observed submission (verbatim):
```python
def contains_duplicate(order_ids):
    duplicate = set()
    for i in range(len(order_ids)):
        seen = order_ids[i]
        if seen in duplicate:
            return True
        duplicate.add(order_ids[i])
```
Issue: lacks `return False` after loop, so no-duplicate cases return `None`. Student then added that final return; 8/8 strict-Boolean tests passed, assessed **9.5/10**.

Final complexity/distributed explanation **1.5/5**. Needs improved understanding of O(n²) vs O(n), O(1) vs O(n) auxiliary space, and process-local state isolation in Kubernetes.
