# AI-Native SRE & Platform Engineering — Learning Lab

A version-controlled 180-day learning journal for Python, data structures and algorithms, production SRE, Kubernetes, security, cloud infrastructure and AI/ML platform engineering.

**Interview target:** March–April 2027. **Current status:** Day 2 in progress (2026-11-29). This is a learning plan, not a guarantee of job placement.

## Recorded progress (assessed work only)

- Day 1: **73.5 / 100** (completed).
- DSA 001, Contains Duplicate: **19 / 25**, included within Day 1 grading (do not add to the Day 1 total again).
- Day 2: **5.75 / 100 earned so far** — complexity 2.5/4; boundary conditions 3.25/4.
- Day 2 parameterized-functions assessment: **not yet submitted**.
- DSA solved: **1 / 180**. DSA 002 Two Sum: pending.

See [assessment log](00-progress-tracker/assessments.md), [progress CSV](00-progress-tracker/progress.csv) and [mistake register](00-progress-tracker/mistakes.md).

## How to navigate
- [**Updated 5-stage interview roadmap**](00-progress-tracker/roadmap.md): **LeetCode/DSA → SRE → Infra/Cloud → AI/MLOps → AI-native Platform Engineering** (March–April 2027 interview target)
- [Daily journal](00-progress-tracker/daily-journal.md)
- **Immediate practice projects:** [Kafka multi-cluster topic/partition comparisons](10-production-projects/kafka-inventory/requirements-and-tests.md) · [Slack EOD deployment thread reconciliation](10-production-projects/slack-eod-deployments/README.md) · [DR post-validation](10-production-projects/dr-post-validation/README.md)
- [Day 1 Python](01-python/day-001/README.md): CPU and memory thresholds, log parsing, AI-generated code review
- [Day 2 Python](01-python/day-002/README.md): algorithmic complexity, boundaries, parameterized functions (in progress)
- [DSA 001 — Contains Duplicate](02-dsa/001-contains-duplicate/README.md)
- [DSA 002 — Two Sum](02-dsa/002-two-sum/README.md) (**no solution until independently attempted**)
- [Kafka inventory synthetic project](10-production-projects/kafka-inventory/README.md)
- [Revision plan](12-revision-notes/revision-calendar.md) and [active-recall cards](12-revision-notes/active-recall-cards.md)
- [Day 2 original assessed submissions](01-python/day-002/submitted-assessments.md) and [boundary regression tests](01-python/day-002/test_assessed_boundaries.py)
- [Daily Git documentation and PR playbook](00-progress-tracker/daily-update-playbook.md)

## Run examples and tests
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
python 01-python/day-001/cpu_monitor.py
```

Examples target Python 3.10+ and use only the standard library for runtime functionality. Test tooling is optional.

## Working rules
1. Attempt the exercise independently before viewing the reference implementation.
2. Store genuine original attempts separately from corrected reference code, and mark reconstructed examples honestly.
3. Record failed tests, time/space costs, edge cases and a concise interview explanation.
4. Use AI to accelerate delivery, **but independently validate, debug and defend the result**.
5. Do not commit employer-proprietary information, real credentials, tokens, certificates, customer/order data or internal endpoints. **This repository is public.** All operational data in this repository is fictional.
6. Use a dedicated branch and PR for future learning updates.

## Curriculum indexes
[Linux & Networking](03-linux-networking/README.md) · [API & Data](04-api-data-engineering/README.md) · [Security](05-security/README.md) · [Kubernetes](06-kubernetes/README.md) · [Cloud & Terraform](07-cloud-terraform/README.md) · [SRE & Design](08-sre-system-design/README.md) · [AI/ML Platform](09-ai-ml-platform/README.md) · [Interviews](11-interview-preparation/README.md)
