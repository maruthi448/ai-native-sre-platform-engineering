# Mistakes register — revisit without embarrassment

| ID | Observed misconception | Correct model | Next practice |
|---|---|---|---|
| M001 | Return an ID/None instead of Boolean | Respect the function contract and every execution path | DSA tests |
| M002 | An absent return is False | Python implicitly returns None, which is not False | Function quiz |
| M003 | >= and > are interchangeable | Equality boundary depends on exact requirement | CPU/cert edge cases |
| M004 | Accept threshold but hardcode 80 | Actually use the threshold parameter | Functions Day 2 |
| M005 | Every loop is O(n²) | Single traversal O(n); pair traversal O(n²) | DSA Two Sum |
| M006 | Hash sets have no memory cost | Usually O(n) additional storage in exchange for expected O(n) lookup | Sets and Two Sum |
| M007 | `b = a` copies a Python list | Assignments bind references to the same object; nested copies differ | Object references |
| M008 | Sets preserve duplicates | Sets store unique hashable values | Kafka topic inventory |
| M009 | Each pod's in-memory set deduplicates across pods | Local process state is isolated/lost; use appropriate durable atomic idempotency | Distributed design |
| M010 | Code-only answer suffices | Explicitly answer output, why, boundary and tradeoff | 60-second explanation |
| M011 | Early return inside a batch loop | Return only after processing all items if required | CPU code-review test |
| M012 | Logical AND on server errors and slow latency | Use OR where either condition independently triggers | Log analyzer |

Status as of 2026-11-29: M003 strongly improved in Day 2; M005 still needs reinforcement; M004 under active practice.

Each future entry should contain: requirement, failed input, root cause, fix, test evidence and scheduled revision.
