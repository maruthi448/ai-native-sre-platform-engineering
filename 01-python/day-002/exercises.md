# Day 2 exercises — active attempts only, NO solution key

## Parameterized functions — 4 marks, not submitted

1. Explain what is wrong with:
```python
def check_memory(memory, threshold):
    if memory >= 90:
        return "HIGH MEMORY"
    return "NORMAL"

print(check_memory(85, 80))
```
State actual output and expected behavior with supplied threshold.

2. Predict outputs and explain default arguments:
```python
def check_cpu(cpu, threshold=80):
    return cpu > threshold
print(check_cpu(85))
print(check_cpu(85, 90))
print(check_cpu(threshold=70, cpu=75))
```

3. Predict output and differentiate `print` from `return`:
```python
def check_health():
    print("HEALTHY")
result = check_health()
print(result)
```

4. Implement without hardcoding thresholds:
```python
def check_kafka_lag(lag, warning_threshold, critical_threshold):
    # TODO: student writes logic
    pass
```
Return NORMAL below warning, WARNING from warning through critical inclusive, CRITICAL above critical. Test at 4000/5000/10000/10001 and with modified thresholds 3000/6000.

## Upcoming
- Object references, copying and aliasing: 4 marks.
- Set membership and dedup: 4 marks.
- Lists/tuples/nested dicts and synthetic Kafka inventory: 25 marks.
- [Two Sum](../../02-dsa/002-two-sum/README.md): 25 marks.
- Project automation and review: 30 marks.

Only add the learner's code and grading results **after actual submission**.
