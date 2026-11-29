# Learning contributions and review workflow

1. Open a dedicated `learning/day-NNN-...` branch; keep `main` stable.
2. Attempt practice without AI first and record original submissions faithfully.
3. If AI provides an implementation, verify requirements, boundary cases, security and time/space before marking it as a reference.
4. Run `python -m pytest -q` and check the PR diff. CI is read-only and does not deploy to infrastructure.
5. Update the [progress ledger](00-progress-tracker/assessments.md), CSV and mistake register; never invent scores or completed exercises.
6. Add an ADR or design explanation for significant architectural decisions.
7. Use synthetic data, never organizational secrets, actual production URLs, customer identifiers or confidential application code.
8. Request review; merge only after tests and verification.
