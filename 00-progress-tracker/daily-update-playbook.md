# Daily Git learning and assessment playbook

## Before coding (5 minutes)
- Open yesterday's mistake register and choose one concept to recall without notes.
- Choose today's *single current exercise*. Keep future reference solutions hidden.
- Define inputs, outputs, exact boundary rules and representative edge cases.

## During the exercise
- Start with your own implementation; save the actual attempt even if it fails.
- Run test cases, record failures, and debug independently.
- Use AI as a reviewer/accelerator *after* your attempt when appropriate.
- Treat AI-generated code as untrusted until independently tested and understood.
- Add time and auxiliary-space analysis and one real-world reliability use case.

## End of day (15 minutes)
1. Commit `day-NNN/README.md` and `concepts.md` or equivalent short notes.
2. Save code with descriptive names; distinguish `student_attempt` from `reference`.
3. Update `00-progress-tracker/progress.csv` **only with graded work**.
4. Add evidence to `assessments.md`, including test inputs, outputs and score.
5. Add or update recurring mistakes in `mistakes.md`.
6. Schedule spaced-repetition dates in `12-revision-notes/revision-calendar.md`.
7. Stage/commit on a feature branch, open a PR, review the diff and merge when ready.

## Before opening a PR
- [ ] No access tokens, client secrets, certificates, kubeconfigs or .env files.
- [ ] No employer-specific private endpoints, real customer/order data, or proprietary source.
- [ ] Synthetic examples and any assumptions are labeled.
- [ ] Tests run; failures are reported rather than hidden.
- [ ] Submitted learner answers are not silently rewritten to look correct.
- [ ] Pending assignments do not contain complete answer keys.
- [ ] Progress totals are not double-counted (DSA 001 is part of Day 1).
- [ ] Explanations distinguish measured runtime from Big-O growth.
- [ ] Each new concept includes at least one production scenario and one recall question.

## Suggested daily commit message
`Day 003: object references, mutable data and Kafka topic maps`

## Weekly reflection
- Most important concept I can now explain unaided:
- New code I wrote without AI:
- Production failure modes I can diagnose:
- Highest-frequency mistakes:
- Next week's focus:
- Evidence for interview-level readiness:
