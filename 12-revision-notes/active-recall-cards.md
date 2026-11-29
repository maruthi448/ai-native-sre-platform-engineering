# Active recall cards — Days 1 and 2

**Usage:** Hide the answers with your hand, say the answer aloud, write 2–5 lines from memory, then verify. Record mistakes and schedule another review. Do not treat reading the answer as mastery.

## Fundamentals

**Q:** What does `float("87.5%".replace("%", ""))` produce?
**A:** Float `87.5`; a raw percent suffix prevents direct `float` conversion.

**Q:** Does a Python function without `return` return `False`?
**A:** No. It returns `None`, an object of type `NoneType`. `None` and `False` are not identical.

**Q:** Why does `a = [1, 2]; b = a; b.append(3)` also modify `a`?
**A:** Both variables refer to the same mutable list. Assignment is not a copy.

**Q:** How many elements are in `set([1001, 1002, 1001])`?
**A:** Two unique values.

**Q:** Distinguish `return` from `print`.
**A:** `return` sends a value to the caller and exits the function; `print` sends text to standard output and does not itself set a function's return value.

## Algorithm complexity

**Q:** One loop that adds n partition counts: time and auxiliary space?
**A:** O(n) time, O(1) auxiliary space (assuming bounded-size integers).

**Q:** One loop that appends every transformed element to a new result list?
**A:** O(n) time, O(n) auxiliary space.

**Q:** Pair comparisons for n distinct records using nested loops with `j = i + 1`?
**A:** n(n−1)/2 comparisons; O(n²) time and O(1) auxiliary space if pairs are not stored.

**Q:** Pair comparisons for 100 topics?
**A:** 4,950.

**Q:** Hash set-based duplicate detection in one process?
**A:** Expected O(n) time and O(n) auxiliary space; check membership before insertion.

## Production SRE judgment

**Q:** If the requirement is alert *above* 80% CPU, does exactly 80.0% alert?
**A:** No. The condition is `cpu > 80`. If 80% *or above*, use `>=`.

**Q:** Why can hardcoding 80 inside `check_cpu(cpu, threshold)` be a production defect?
**A:** Caller-provided thresholds for different workloads/markets are silently ignored.

**Q:** What are the three threshold tests for an integer boundary of 5000?
**A:** 4999, 5000, 5001, with expected outcomes derived from the exact policy.

**Q:** Can a Python set in one Kubernetes pod prevent duplicates across all consumer pods and restarts?
**A:** No. Process memory is neither shared nor durable. Use an appropriate durable, atomic idempotency mechanism and account for Kafka replay/rebalance and business side effects.

**Q:** Why might storing a million records in a second list matter to an SRE?
**A:** Auxiliary O(n) memory can increase pressure against container memory limits, potentially causing OOM termination; benchmark actual object overhead.

## Short interview narration template

1. State the requirement and equality/edge-case policy.
2. Explain the data structure and core algorithm.
3. Identify time and auxiliary-space cost.
4. Describe a failing test and how you would detect/fix it.
5. Link the engineering choice to a production reliability outcome.

### Scheduled revision
Day 3 → Day 5 → Day 9 → Day 16 → Day 32 → Day 62; repeat any failed card sooner.
