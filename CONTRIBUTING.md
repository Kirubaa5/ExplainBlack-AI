# Contributing
1. Recover context using CLAUDE.md before making changes; select the authorized phase.
2. Work on a topic branch, inspect existing changes, never overwrite uncommitted work.
3. Add synthetic tests and update requirement IDs and phase evidence alongside code.
4. Keep routes thin; services orchestrate; domain logic is deterministic and independent of SDK/ORM. Use dependency inversion for adapters.
5. Content changes require schema validation, stable keys, monotonic immutable version, prerequisite DAG validation and subject review. Never silently edit a published rubric.
6. Use Conventional Commits, no secrets/private recordings/transcripts/restricted datasets. Check `git diff --cached` before committing. Follow attribution specified for the session.
7. Baseline experiments need seed, dataset/split hash, prompt/model/version, metrics and negative results. Do not merge unsupported accuracy or novelty claims.
8. Review endpoints for ownership checks, quota exhaustion, prompt injection, CSRF and upload limits. No admin feature contributions.

Phase 0 checks are listed in README. Full test/build/provider/DB checks become required as implemented, not before. A skipped check is not a pass.
