# Parameterized functions — explanation, assessment PENDING

## Signature, parameters and arguments
```python
def check_cpu(cpu, threshold=80):
    return cpu > threshold

check_cpu(85)                        # default threshold 80
check_cpu(85, 90)                    # positional arguments
check_cpu(threshold=70, cpu=75)      # keyword arguments
```

A parameter is the variable in the function definition; an argument is the supplied call value. Supplying `threshold` but ignoring it and hardcoding `80` is a functional error.

## Returning vs printing
`return` gives a value to the caller, and exits the function. `print` writes to output; if a function has no `return`, the caller receives `None`.

## Production use cases
Reusable health/classification functions can be called from a Python CLI, FastAPI route or a read-only AI/MCP tool. Keep input validation, authentication, logging and audit separate as architecture grows.

**The learner has not yet submitted the four-question functions assessment. Keep its solution hidden until after independent attempt.**
