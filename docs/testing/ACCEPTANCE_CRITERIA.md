# Acceptance criteria
## Phase 0
- All requested permanent documents and six reports in each of eight phase folders exist, contain actionable specifications and mark future implementation pending.
- Root constraints, safe environment template and recovery instructions are present; no real secrets or student data.
- Complete 27-entity ER/data dictionary and migration plan; architecture/provider/API/voice/security contracts are specified.
- Pydantic and TypeScript assessment definitions match; tests cover known IDs/exact target/evidence/null scores. Runtime execution may remain blocked but must be explicitly reported, not counted as passed.
- Research metadata statuses distinguish verified fields from pending, with no invented results/novelty. Curriculum schema/examples are not represented as all 30 reviewed topics.
- Git diff reviewed and verified local work committed. Push blocked status and manual recovery are recorded if tools/permissions prevent publishing.

## Future product exit gates
Auth: student A cannot access any resource of B; replayed refresh revokes family. Assessment: every targeted concept exactly once, contradiction supported by evidence, weighted accuracy != coverage. Voice: full eight-turn or early-complete session with zero required keystrokes, re-record available, microphone tracks closed on exit. Content: 30 reviewed topics, DAG and immutable imports. Review: stable scheduling on repeated/retried submissions, null unassessed retention. Deployment: HTTPS/private secret store/backup restore and privacy deletion verified. All require actual tests in owning phase.
