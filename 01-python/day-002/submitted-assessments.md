# Day 002 — assessed learner submissions (2026-11-29)

These are the learner's answers from our conversation, distinguished from reference implementations. **Do not edit original attempts into passing code.** Day 2 is still in progress.

## Assessment A — Time and auxiliary space (2.5/4)

1. **Direct index access — 1/1.** Learner: "time and space is less since we are reading he list once and getting the exact index value ... no comparison here o(1)". Correct classification: O(1) time, O(1) auxiliary space. Clarification: direct index access does not traverse the list.
2. **Sum a list — 0.5/1.** Learner initially called the single loop O(n²) with `n(n-1)/2`, also correctly identified constant memory and total 30. Correct: O(n) time, O(1) auxiliary memory. Nested-loop pair-count formula does not apply.
3. **Build a second list — 1/1.** Learner correctly gave O(n) time, O(n) auxiliary memory and output `[24, 12, 16, 8]`. An empty `[]` is a list, not a set.
4. **Compare each pair — 0/1.** Learner gave O(n) time, O(n) space and 100 comparisons for 100 distinct topics. Correct: 4,950 pairs, O(n²) time, O(1) auxiliary space. Set-based duplicate detection requires 100 membership checks for 100 distinct IDs, expected O(n) time and O(n) additional storage.

## Assessment B — Threshold boundary conditions (3.25/4)

### Q1. Kubernetes memory (0.75/1)

Student implementation (verbatim):

```python
if memory >= threshold:
    print(f"Alert: HIGH MEMORY")
```

Expected outcomes: 89% no alert, 90% alert, 91% alert. Logic was correct; learner omitted the requested explicit outcomes. F-string is unnecessary without interpolation.

### Q2. API latency (0.75/1)

Student implementation (verbatim):

```python
latency = 1000
threshold = 1000

if latency > threshold:
    print("HIGH LATENCY")
else:
    print("NORMAL")
```

Expected outcomes for 999, 1000, 1001 ms: NORMAL, NORMAL, HIGH LATENCY. Learner fixed the bug but did not explicitly articulate the previous `>=` defect or equality behaviour in prose.

### Q3. Kafka consumer lag (1/1)

Student implementation (verbatim):

```python
if consumer_lag < 5000:
  print("NORMAL")
elif consumer_lag >= 5000 and consumer_lag <= 10000:
       print("WARNING")
elif consumer_lag > 10000:
      print("CRITICAL")
else:
      print("")
```

Works for the specified **integer lag** values. The final `else` is unreachable for ordinary integers and the second comparison can be simplified, but the submission satisfied the task.

### Q4. Certificate renewal (0.75/1)

Student implementation (verbatim):

```python
if remaining_days < 0:
    status = "EXPIRED"
elif remaining_days <= 60:
    status = "RENEWAL REQUIRED"
else:
    status = "VALID"

print(status)
```

Expected outcomes: -1 EXPIRED, 0 and 60 RENEWAL REQUIRED, 61 VALID. Logic correct; expected outcomes were not enumerated in prose.

### Test record

The earlier assessment reported **16 of 16 boundary cases passing**. The reproducible standard-library test harness in [test_assessed_boundaries.py](test_assessed_boundaries.py) checks the exact logic and sample inputs without replacing the student's code with an optimized version.

## Assessment C — Parameterized functions

**Not yet attempted or graded.** Prompts in [exercises.md](exercises.md). Do not add completed solutions before the learner attempts the exercise.

## Lessons for the next assessment

- Answer **all parts** of the question: output, code, reasoning and exact boundary.
- Distinguish O(n) traversal from O(n²) pairwise comparisons.
- Use the supplied parameters, not constants hidden in function logic.
- Review the test table before submitting an AI-assisted change.
- Keep these recordings separate from corrected educational reference code.
