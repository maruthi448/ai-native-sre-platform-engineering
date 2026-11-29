# Disaster-recovery post-validation automation — implementation specification

**Status: planned, not implemented.** Recreates production-style DR assurance using fictional services and clusters. No real failover operation or production mutation from this exercise.

## Business goal
After a controlled DR event/failover, verify that agreed infrastructure and application conditions satisfy recovery acceptance criteria, and deliver an **evidence-backed PASS/FAIL/UNKNOWN report** for review.

## Suggested configuration (fictional)
```yaml
run_id: dr-exercise-001
market: example-market
region_before: region-a
region_after: region-b
rto_target_minutes: 30
rpo_target_seconds: 120
services:
  - name: sample-picking-api
    namespace: demo
    minimum_ready_replicas: 2
    expected_route: "synthetic.local"
    health_path: "/health/ready"
    latency_p95_ms_max: 500
```

## Read-only validation stages
1. **Scope, inventory and baseline:** list workloads, expected region, cluster/context, dependencies, authorized endpoints, previous healthy SLI values, expected Kafka topic/consumer lag/offset and DB checks. Mark missing baseline UNKNOWN, not PASS.
2. **Cluster and workload:** correct target context/region, node health, deployment/statefulset ready vs desired, rollout state, pod restart/OOM/events, probes and HPA.
3. **Networking:** DNS routing, ingress/Istio virtual routing and mTLS/connectivity through approved read-only health checks. Distinguish DNS lookup, TCP/TLS handshake, proxy and app-level failures.
4. **Data layer:** DB connectivity, safe read-only sample queries, replication state/lag, cache accessibility, Kafka topic presence/partition configuration, consumer lag and event-processing health.
5. **SLO / traffic:** traffic restored, 5xx and p95/p99 latency against recorded thresholds, application availability/throughput. Use adequate windows to avoid classifying missing data as healthy.
6. **Recovery objectives:** capture event times, RTO from agreed incident/recovery markers, RPO from trusted source-specific replication markers. If no reliable markers exist, mark not measured; do not fabricate RPO/RTO.
7. **Evidence aggregation:** deterministic rules for PASS/FAIL/UNKNOWN/NOT_APPLICABLE, timestamps, clusters, check IDs, exceptions, raw metric pointers and remediation owners.

## Safety design
- Read-only operations by default; **no automatic failover, restart, scale, secrets rotation or traffic switching**.
- Namespace- and cluster-scoped permissions, separate client contexts, no cluster-admin assumption.
- Per-API timeouts, exponential backoff + jitter where safe, bounded parallelism and rate limits.
- Never log tokens or dump private payloads; emit synthetic fixtures in the public repo.
- Degraded/unreachable control plane or monitoring service => UNKNOWN/PARTIAL, not a false PASS.
- Any future destructive/remediation action requires explicit authorization, approved change control, dry-run and rollback.

## Proposed JSON output (fictional)
```json
{
  "run_id": "dr-exercise-001",
  "observed_at": "2026-11-29T18:00:00Z",
  "target_region": "region-b",
  "overall": "UNKNOWN",
  "checks": [
    {"name": "deployment_readiness", "status": "PASS", "evidence": {"ready": 2, "desired": 2}},
    {"name": "dns_resolution", "status": "PASS", "evidence": {"route": "synthetic.local"}},
    {"name": "rpo", "status": "UNKNOWN", "reason": "trusted recovery point unavailable"}
  ],
  "partial": true
}
```

## Minimal milestones / acceptance tests
1. Write pure threshold and status functions; boundary tests for equality/negative/missing values.
2. Parse a mocked Kubernetes deployment/readiness payload and aggregate results without hardcoded identifiers.
3. Add fake DNS/API/DB/Kafka checks and injection of failures; ensure UNKNOWN on timeout and lack of evidence.
4. Produce per-service and overall JSON + CSV with evidence and cutoff timestamps.
5. Run synthetic simulation with partial outage; document RTO/RPO measurement methodology and review checklist.
6. Integrate only with explicitly authorized company systems; follow internal DR runbooks.

## Growth path
Later connect Kafka topic comparison and Slack deployment reconciliation as **evidence sources**, not as unconditional proof of recovery. AI can summarize check failures and cite evidence; it must not invent missing data or perform unauthorized remediation.
