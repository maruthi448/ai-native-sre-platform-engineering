# Day 1 — Observed student code and review notes

**Source fidelity:** Only snippets preserved accurately from the conversation are labeled *verbatim*. Full earlier CPU, memory, log analyzer and brute-force submissions are not reproduced: their source text is not fully available here. Corrected learning references are in separate .py files.

## DSA 001 set solution — first observed attempt (verbatim)
```python
def contains_duplicate(order_ids):
    duplicate = set()
    for i in range(len(order_ids)):
        seen = order_ids[i]
        if seen in duplicate:
            return True
        duplicate.add(order_ids[i])
```
Issue: if no duplicate exists, execution falls through and returns `None`. A subsequent attempt added `return False` outside the loop; final 8/8 tests and score 9.5/10.

## Day 1 AI-generated code review — student submitted corrected function (verbatim)
```python
def check_cpu(services, threshold):
    for i in range(len(services)):
        data = services[i].split("|")
        name = data[0]
        cpu = data[1]
        cpu = float(cpu.replace("%", ""))
        if cpu >= 80:
            print(f"{name}: HIGH CPU")
        else:
            print(f"{name}: NORMAL")
    return True
```
Two observed gaps: boundary `>=` not `>` and ignored `threshold`. This printed results but returned an unconditional True. Student scored 5.5/15 in this review including written explanation.

## Previous AI-generated starting script (the review target, not written by student)
```python
def check_cpu(services, threshold):
    for i in range(len(services)):
        data = services[i].split("|")
        name = data[0]
        cpu = data[1]
        if cpu >= 80:
            print(f"{name}: HIGH CPU")
        else:
            print(f"{name}: NORMAL")
        return True
```
Original defects include str-vs-int comparison, premature return inside loop, hardcoded threshold and wrong equality policy.

**Do not treat any of these original attempts as a correct production-ready implementation.**
