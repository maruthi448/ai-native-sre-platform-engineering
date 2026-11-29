# AI-native engineering roadmap (revision 2026-11-29)

**Career sequence:** **LeetCode / DSA → SRE → Infrastructure / Cloud → AI / MLOps → AI-native Platform Engineering.**

**Learning sequence, not isolated silos:** Core DSA practice continues every week while SRE, cloud, AI and platform competencies accumulate. The destination is a Senior SRE / Platform Engineer who can design, code, debug and own AI-enabled infrastructure, not a beginner ML researcher. Staff scope is a stretch requiring independently verifiable organizational impact.

**Starting point:** ~8.6 years of DevOps/SRE work, strong exposure to production AKS/Kubernetes, Kafka, CI/CD, TLS, fulfillment microservices, observability, migrations and DR; Python fundamentals in progress. **Capacity:** up to 4 hours per study day. **Interviews:** begin selective applications and referrals in February 2027; March–April 2027 as target interview window. Hiring/offer timing is not guaranteed. Original 180-day program remains the deeper continuation after April where necessary.

## Study framework: two interview formats + production ownership

| Mode | Practice | Evidence |
|---|---|---|
| AI-free coding | Unseen Python/DSA under time pressure, no assistants | Correct tests, reasoning, complexity and explanation |
| AI-assisted engineering | Explore/debug a broken multi-file project using AI; review output for security, tests, performance, failure handling | Minimal safe diff, reproducible regression test, audit of AI mistakes |
| Senior SRE/platform engineering | Design, debug, automate and operate distributed systems | Incident runbooks, SLO/tradeoff reasoning, production-grade code and credible impact stories |

**Interview policy varies by company, job and round:** never assume AI tools are permitted. Do not invent fixed interview-score weightings.

## Default daily time budget (240 minutes)

- **75m — Independent Python + LeetCode/DSA:** learn required language syntax, write algorithm independently, discuss time/auxiliary space, test boundary cases.
- **75m — SRE / distributed systems / cloud design:** one real production-style scenario with diagnostic commands, architecture and failure modes.
- **60m — AI-assisted automation / AI–ML platform:** complete meaningful code in a synthetic project; audit generated output, add tests and security checks.
- **30m — Revision / Git / explanation:** 15m active recall, 15m notes, score update and commit. Every 7th day shift into timed mock, retrospective, integration and catchup.

**Real workplace deadlines take precedence when appropriate.** Use the immediate Kafka, Slack and DR automations as today's coding practice (without copying employer-private code/data). As interview season approaches, replace some build time with timed mocks.

## Stage 1 — LeetCode / DSA + Python core (ongoing)

**Target:** 150 *curated unique* problems by end-April 2027 where feasible: 30 easy, 105 medium, 15 hard as a stretch; begin with easier problems and pattern mastery. Retain original 180-unique-problem long-term stretch, not simultaneously a required March deadline.

**Patterns:** arrays/strings, hashing (set/dict), two pointers, sliding windows, prefix sums, stacks/queues, binary search, linked lists, trees/heaps, DFS/BFS, graphs, intervals/greedy, backtracking, dynamic programming, union-find/trie where justified.

**Python depth:** functions/parameters/returns, object references/mutability, exceptions, dataclasses/typing, iterators/generators, files, JSON/JSONL/CSV/YAML, requests/httpx, timezones, testing/pytest, profiling, async/threads/processes, API auth and careful error handling. Learn SQL in parallel.

**Learning loop:** understand → brute force independently → test → optimized approach independently → derive time/space → connect to SRE use case → review an AI-generated alternative → save original vs corrected code separately → spaced repetition.

**Coding readiness gate:** unfamiliar easy in ~15–20 min; unfamiliar medium in ~25–35 min; eventually two unseen mediums in 70 min with clear explanations and edge cases. These are training targets, not company requirements.

## Stage 2 — SRE fundamentals and distributed reliability (December–February, then continuous)

- Linux processes, scheduling, memory/OOM, filesystems, CPU/IO and network debugging.
- DNS/TCP/TLS/HTTP/2, proxying, service discovery, ingress/Istio/Envoy and mTLS.
- Kubernetes internals, probes, QoS, HPA/VPA, node scheduling, CNI, storage, rollouts, failure domains.
- Kafka partitioning, group rebalances, lag, retention, replication, retries/DLQs, idempotency, ordering, disaster recovery.
- SQL/NoSQL and Redis: transactions, locks, isolation, indexing, consistency, caches and backpressure.
- Observability: metrics/logs/traces, OpenTelemetry, Grafana, Dynatrace/OpenObserve-like capabilities; SLI/SLO/error budgets, MTTD/MTTR, capacity, chaos, runbooks, rollback.
- Architecture: multi-region failover, payment/order state machines, delivery/event pipelines, data consistency and rate limiting.

**Evidence:** twenty scenario writeups before March, at least one multi-service incident simulation and a complete DR post-validation report. Grow toward fifty scenarios by Day 180.

## Stage 3 — Infrastructure / Cloud / Platform (January–March)

- Azure/AKS, identity and workload identity, networking and private access, Key Vault, Azure Blob, managed DBs, Azure SDK.
- Terraform providers/modules/state/locking/drift/plan/approval gates; GitHub Actions/Jenkins, secure CI/CD, Argo CD/GitOps, repo scaffolding, policy-as-code.
- Secure, authorized multi-cluster inventory with per-cluster credentials/context isolation, concurrency limits, retries/backoff, partial-failure representation and audit logs.
- REST/FastAPI, Pydantic, PostgreSQL, Redis, CSV/Parquet, paginated/chunked processing for millions of rows; simple React UI as optional presentation.
- OWASP, supply-chain scanning, SBOM, least privilege, secrets management, RBAC, token handling, TLS verification, compliance evidence.

**Evidence:** the three workplace-inspired automation projects below with synthetic fixtures, repeatable tests and clear risk controls. One integrated read-only reliability API by March.

## Stage 4 — AI / MLOps foundations (February–March)

- Python NumPy/pandas, statistics, scikit-learn, feature engineering, train/test splits, leakage, cross-validation, classification/regression/clustering and **PCA**.
- Incident/lifecycle classification on synthetic Kafka, Slack or monitoring data; precision/recall and confusion matrix, explain false positives.
- MLflow model tracking/registry, API deployment, monitoring/rollback and drift; versioning and reproducible pipelines.
- AI infrastructure basics: model serving, batching, caching, tokens, GPU memory/VRAM, scheduling, latency, throughput and cost; advanced CUDA/distributed training can continue later.
- Evaluate where deterministic rules beat an ML model; do not apply an LLM where exact deployment event schemas suffice.

**Evidence:** one evaluated incident classifier + model-serving service with baseline rule-based comparison and rollback plan.

## Stage 5 — AI-native Platform Engineer (March–April, advanced after April)

- LLM API use, embeddings, RAG ingestion/chunking/retrieval/reranking/grounding and evaluation (retrieval and answer quality).
- Tool-calling agents, MCP concepts and scoped servers, workflow orchestration, prompt/context engineering and reproducible agent evaluation.
- AI engineering security: prompt injection, tool permission boundaries, data leakage, scoped identity, approval for mutations, dry-run, audit, human-in-the-loop and safe fallbacks.
- AI-assisted code review, testing, design docs, incident triage, knowledge retrieval and observable agent workflows; track time saved *and correctness*.
- Architecture: React/dashboard (optional) → FastAPI auth/RBAC → read-only infra adapters and AI troubleshooting → policy/approval gate → narrowly scoped tools; PostgreSQL/Blob/vector index, OTel traces and cost telemetry.

**Capstone:** an AI-assisted SRE Reliability Control Plane combining (a) Kafka topic drift, (b) Slack deployment EOD reconciliation and (c) DR post-validation. The AI component is a **read-only explanation/evidence assistant by default**. Production changes require separate authorization, review and explicit approval.

## Three immediate work-derived projects — do these FIRST (coming days)

| Priority | Project | User-facing output | First independent Python concepts |
|---|---|---|---|
| P0 | [Kafka topic and partition comparison](../10-production-projects/kafka-inventory/README.md) | Missing/mismatched/unreachable cluster report, JSON + CSV | nested JSON, dictionaries, sets, composite keys, normalization, error handling |
| P0 | [Slack end-of-day deployment reconciliation](../10-production-projects/slack-eod-deployments/README.md) | Thread-based completed/pending/not-started/failed/unknown deployments with evidence | timezone-aware epoch timestamps, HTTP/OAuth, pagination, nested JSON, event correlation |
| P0 | [DR post-validation automation](../10-production-projects/dr-post-validation/README.md) | Per-cluster/service PASS/FAIL/UNKNOWN evidence report after recovery | functions/config, API/Kubernetes clients, concurrency, baselines, SLO, audit |

Deliverables start as **sanitized simulated implementations**. Don't publish employer IP, private infrastructure diagrams, real Slack messages, identifiers, credentials, customer data or operational endpoints in this public repository. Requirements may be translated into generic examples; actual work against company systems must follow organizational policy.

## December 2026 — explicit LeetCode / DSA schedule

**Target:** 30 *new* problems from December 1–28, with December 29–31 reserved for timed review and weak-pattern re-solves. **Difficulty:** 15 Easy, 15 Medium (according to LeetCode's commonly listed difficulties). This is an aspirational schedule, not a reason to copy solutions or skip concepts. DSA 001 Contains Duplicate completed in November is not counted again. DSA 002 Two Sum is next.

| Week | Pattern | Problems (difficulty) |
|---|---|---|
| Dec 1–7 | Arrays, hashing, dictionaries | Two Sum (E); Valid Anagram (E); Group Anagrams (M); Two Sum II – Input Array Is Sorted (M); Majority Element (E); Top K Frequent Elements (M); Intersection of Two Arrays (E) |
| Dec 8–14 | Strings, two pointers | Valid Palindrome (E); Reverse String (E); Move Zeroes (E); Best Time to Buy and Sell Stock (E); Container With Most Water (M); 3Sum (M); Is Subsequence (E) |
| Dec 15–21 | Sliding window and prefix sums | Contains Duplicate II (E); Maximum Average Subarray I (E); Minimum Size Subarray Sum (M); Longest Substring Without Repeating Characters (M); Longest Repeating Character Replacement (M); Subarray Sum Equals K (M); Find Pivot Index (E); Range Sum Query – Immutable (E) |
| Dec 22–28 | Stack, binary search, intervals | Valid Parentheses (E); Min Stack (M); Daily Temperatures (M); Binary Search (E); Search Insert Position (E); Search in Rotated Sorted Array (M); Merge Intervals (M); Koko Eating Bananas (M) |
| Dec 29–31 | Consolidation | Re-solve previously failed medium problems without AI, timed mock, Git notes, mistake review; **do not count re-solves as new unique problems** |

**Daily:** 75m LeetCode/Python, 75m SRE/distributed systems, 60m actual sanitized Kafka/Slack/DR automation coding, 30m review/test/Git. Some medium problems require >1 session; prioritize independent mastery over exact daily quotas. For each problem save original attempt, boundary cases, brute/optimized tradeoff, Big-O, and a production-facing explanation. This DSA strand continues in January–April while other stages build.

## Month-by-month operational milestones

| Month | DSA cumulative target | Main technical focus and tangible output |
|---|---:|---|
| **Nov 29–Dec 2026** | 25–30 | Finish Day 2 functions quiz; Two Sum; complete synthetic prototypes and tests for Kafka, Slack and DR; production-safe Python foundations; review with employer-approved auth/interfaces |
| **January 2027** | 65–75 | FastAPI, SQL/Postgres, async/concurrent collectors, retries, OAuth/TLS, secure reporting; reusable multi-cluster library |
| **February 2027** | 100–115 | Linux/network/K8s/Kafka deep dives; Terraform/Azure/GitOps, observability, DR and distributed architecture; referrals/applications; mocks |
| **March 2027** | 130–140 | NumPy/pandas/scikit-learn/PCA, MLflow, RAG/MCP and agent evaluation; reliability control plane; timed coding/system design/SRE incident mocks |
| **April 2027** | 150 (stretch) | Company-specific mock loops, real applications, architecture/leadership stories, re-solve weak patterns; optionally advance GPU/model-serving work |

Avoid rigid quotas if weak fundamentals demand deliberate practice. A few mastered unseen problems matter more than many memorized solutions.

## Interview readiness gates (evidence-based)

- Solve unseen Python/DSA exercises under time pressure without AI; explain complexity and tests.
- Independently debug a multi-file Python codebase; then use AI, identify its defects and defend final diff.
- Build authenticated, retry-safe, paginated APIs; handle missing/malformed JSON and large data within memory constraints.
- Explain Kafka rebalances/idempotency, multi-cluster failure modes, TLS/OIDC, Kubernetes debugging and DR RPO/RTO with tradeoffs.
- Demonstrate three tested automation projects and synthetic test fixtures (not private production data).
- Explain AI/MLOps fundamentals including **PCA**, a measured model baseline, RAG evaluation, MCP tool authorization and safe agent behavior.
- Present at least eight authentic STAR stories (DR, migrations, cert automation, Kafka, CI/CD, incident response, cost and cross-team initiatives), with real metrics only when defensible.
- Finish several external or realistic mocks; update the plan based on feedback, not arbitrary numerical completeness.

## Score integrity and knowledge retention

- **Day 1:** 73.5/100 complete; **DSA 001:** 19/25 already included in Day 1.
- **Day 2:** 5.75/100 earned so far (complexity 2.5/4; boundaries 3.25/4); parameterized functions and Two Sum remain pending; **no spoiler solutions**.
- Track original submissions, reference code, assessed scores, tests and vulnerabilities separately.
- Revision intervals: +1, +3, +7, +14, +30, +60 days; every 7th study day is retrospective and mock/integration.
- [Progress tracker](progress.csv) · [Mistakes register](mistakes.md) · [Daily journal](daily-journal.md).
