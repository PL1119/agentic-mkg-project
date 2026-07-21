# Distributed Collaboration Design

This is a future-facing high-level design only. No networking or distributed execution is proposed for the current phase.

## 1. Principle

Do not let future multi-device collaboration force a rewrite of the knowledge model later.

## 2. Recommended Shape

Short-term:

- Keep local artifact workflow.
- Introduce stable IDs, proposal IDs, and version metadata now.

Future-ready target:

- Central graph service as authority.
- Local caches or local read replicas for devices.
- Proposal-based write path.

## 3. Core Design Choices

### Central graph service vs local graph copies

Recommendation:

- Central authoritative service later.
- Local read caches allowed.

Reason:

- Authoritative update control, conflict detection, and rollback are much simpler centrally.

### Graph-update proposals

- Every writer emits proposals, not direct graph mutations.
- Proposal includes:
  - proposer identity
  - source device
  - request ID
  - evidence
  - target version

### Agent identity

- Stable `agent_id`
- `agent_role`
- `device_id`
- `run_id`

### Request identity

- Stable `request_id` for each user or pipeline job.

### Provenance

- Every accepted record should retain:
  - `created_by_agent_id`
  - `created_from_request_id`
  - `accepted_in_version`
  - `source_evidence_ids`

### Versioning

- Monotonic graph version IDs.
- Proposal targets a base version.
- Acceptance creates new version.

### Concurrency model

Recommendation:

- Optimistic concurrency with version checks.

Reason:

- Better fit than heavy locking for mostly read-heavy scientific workflows.

### Duplicate updates

- Duplicate detection at proposal intake.
- Use canonical signatures for:
  - equation text
  - purpose
  - target quantity
  - paper provenance

### Conflicting updates

- Conflicts do not overwrite prior facts.
- Controller marks:
  - accepted
  - contested
  - superseded
  - coexisting alternative

### Offline agents

- Can prepare proposals locally.
- Cannot authorize authoritative writes while offline.

### Synchronization

- Sync proposals and local read cache against authoritative graph version.

### Access control

- Read-only roles:
  - Implementer
  - general user query agents
- Proposal roles:
  - Builder
  - Verifier
- Authoritative write role:
  - Graph Update Controller

### Audit logs

- Immutable decision log for:
  - proposal receipt
  - duplicate/conflict findings
  - review decision
  - rollback

### Rollback

- Rollback should target accepted proposal sets or graph versions, not ad hoc node deletions.

## 4. Minimum Metadata To Add Early

- `record_id`
- `proposal_id`
- `version_id`
- `created_at`
- `created_by`
- `request_id`
- `status`
- `supersedes`
- `conflicts_with`

Adding these fields early avoids blocking future distributed work.
