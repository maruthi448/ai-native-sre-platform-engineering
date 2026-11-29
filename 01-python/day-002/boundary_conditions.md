# Boundary conditions — assessed 3.25/4

Exact words matter: **exceeds** uses `>`; **reaches or exceeds** uses `>=`. Test below, at, above boundary.

## Student's assessed submissions (verbatim logic)
```python
# Memory 90% or higher
if memory >= threshold:
    print(f"Alert: HIGH MEMORY")

# API latency strictly exceeds 1000 ms
if latency > threshold:
    print("HIGH LATENCY")
else:
    print("NORMAL")

# Kafka consumer lag
if consumer_lag < 5000:
    print("NORMAL")
elif consumer_lag >= 5000 and consumer_lag <= 10000:
    print("WARNING")
elif consumer_lag > 10000:
    print("CRITICAL")
else:
    print("")

# Certificate days remaining
if remaining_days < 0:
    status = "EXPIRED"
elif remaining_days <= 60:
    status = "RENEWAL REQUIRED"
else:
    status = "VALID"

print(status)
```

Results: 16/16 specified boundary cases passed in prior evaluation. Marks were deducted for not explicitly spelling out requested outputs/explanations.

## Expected cases
| Policy | Below | At boundary | Above |
|---|---|---|---|
| memory >= 90 | 89: no alert | 90: alert | 91: alert |
| latency > 1000ms | 999: normal | 1000: normal | 1001: high |
| lag warning 5000, critical >10000 | 4999: normal | 5000: warning; 10000: warning | 10001: critical |
| certificate expired <0, renewal <=60 | -1: expired | 0 and 60: renewal | 61: valid |

Improvement opportunity: simplify redundant `elif` ranges when previous branches already constrain the range. These are instructional policies; real alert thresholds differ. Certificate checks in production should use timestamps, not rounded integer day counts.
