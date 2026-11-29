# Slack EOD deployment thread reconciliation — implementation specification

**Status: not yet implemented; current workplace-inspired requirement.** Work only with authorization. This public repo must contain fake channel IDs, fake messages and fake timestamps.

## Objective
For a specified **calendar date and reporting timezone**, collect relevant channel messages and thread replies, reconstruct **deployment runs**, and emit a JSON/CSV report:
- COMPLETED: explicit successful terminal event.
- IN_PROGRESS: explicit start event, no terminal event by report cutoff.
- NOT_STARTED: explicit planned/scheduled record with no start as of cutoff.
- FAILED / CANCELLED: explicit terminal failure/cancellation if present.
- UNKNOWN: insufficient/conflicting information, missing data, permissions or API failure.

Never infer NOT_STARTED from absence of an event without a known planned deployment record.

## Architecture
1. Input `channel_id`, report `date`, IANA `timezone`, `report_cutoff` and optional candidate deployment IDs.
2. Convert local midnight to epoch seconds using `datetime` + `zoneinfo`; represent a day as [start, next-day start). Avoid naive datetimes and fractional-timestamp float conversions.
3. Call Slack `conversations.history` for authorized channel history with oldest/latest and cursor pagination.
4. Discover **reply events** on that day even if their parent thread predates day start: an EOD snapshot restricted to parents created today can miss activity; use an approved event index/cache, message search with appropriate permissions, or sufficiently bounded parent-thread lookup, depending on workspace capabilities.
5. For every relevant parent `thread_ts`, call `conversations.replies` with cursor pagination; retain exact Slack timestamp **strings**; filter events by correct message timestamp and EOD cutoff.
6. Normalize payloads and identify a **stable deployment key** (pipeline run ID, application, environment, market, version). Correlate start/complete/failure/cancel events in chronological order. Thread may contain several runs.
7. Emit structured, deterministic EOD status including evidence message timestamps, last-event timestamp, input completeness, error flags, schema version and source metadata.
8. Honor API HTTP 429 `Retry-After`, error envelopes with `ok:false`, transient retry/backoff, timeouts, paging and token scope constraints. Some Slack installation types have stricter rate limits; verify app-specific limits before fan-out.

## Minimum JSON output (fictional)
```json
{
  "report_date": "2026-11-29",
  "timezone": "Asia/Kolkata",
  "cutoff": "2026-11-30T00:00:00+05:30",
  "deployments": [
    {
      "deployment_id": "synthetic-run-001",
      "application": "sample-picking",
      "environment": "test",
      "status": "COMPLETED",
      "thread_ts": "1790000000.123456",
      "evidence_ts": ["1790000010.000001", "1790000300.000002"]
    }
  ],
  "partial": false,
  "errors": []
}
```

## Acceptance tests
- Date range excludes the next local day and handles DST zones if relevant.
- History and replies include several paginated pages.
- A parent created yesterday has a relevant reply today.
- Two deployments of the same application in one thread do not overwrite each other.
- No start but known scheduled record => NOT_STARTED; no record => UNKNOWN.
- Failure and cancelled statuses are not treated as completed or merely pending.
- Slack API returns missing scope, non-200 HTTP, `ok:false`, timeout, or 429; report is marked partial and never falsely authoritative.
- No secrets/message bodies appear in public test assets or verbose logs.

## Learning path
1. Write date→epoch converter and test boundaries independently.
2. Write pagination client against a fake transport; practice JSON dictionaries, request headers and timeout handling.
3. Write pure event normalization and classification functions with synthetic fixture messages.
4. Add CLI argument parser, unit tests, JSON/CSV output, and a safe scheduled EOD mode.
5. Only with explicit workplace authorization, integrate with internal Slack app and review its scopes/retention policy.

Do not publish real Slack channel/thread history to this repository.
