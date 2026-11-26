# Hermes Global Autopilot V4.4.1 — Enterprise Safety-First Continuous Autonomy

**Status:** `PROPOSED / PASS_DOCUMENT candidate only`; runtime and build `NOT_STARTED`.
**PRJ-ID:** `PRJ-HERMES-GLOBAL-AUTOPILOT` (provisional until registry checked).
**Mode:** `BROWNFIELD_RECOVERY -> CHANGE_ONLY`. **Profile:** `ECOSYSTEM` with stricter per-project `REGULATED` overlays as applicable.
**Baseline:** V4.4 proposal; preserves V4.3 coexistence and earlier approved project-specific mandates. V4.2 exact source audit `NOT_RUN` (unavailable).
**Purpose:** continuous engineering within accountable, bounded Owner authority — never unconditional autonomy.

## Executive invariant

**Security > Privacy > Authorization > Verified quality > Continuous execution > Token efficiency.** This is a priority hierarchy for resolving conflicts, not permission to disable autonomy. Human interruption should approach zero **only for actions already approved and successfully enforced**.

## Traceable requirements catalog (draft; not Owner-approved)

| ID | Priority | SHALL requirement | Acceptance test IDs |
|---|---|---|---|
| OBJ-GA44-01 | P1 | Reduce unnecessary human interruption per accepted GREEN slice, without increasing unauthorized effects or severity-1 escapes; baseline and comparative period measured | T441-01,T441-03 |
| BUS-GA44-01 | P0 | A project grant covers only identified local engineering outcomes and may not transfer authority across projects | T441-04,T441-14 |
| BUS-GA44-02 | P0 | Critical rights/security/finance/deployment authority stays with accountable humans | T441-05,T441-08 |
| FR-GA44-01 | P1 | Controller SHALL admit a task only after grant, approved requirement, repo identity, effect and native policy checks | T441-01,T441-02,T441-04,T441-06 |
| FR-GA44-02 | P1 | Controller SHALL continue eligible DAG tasks and bounded-repair recoverable defects; isolate blocked branches | T441-03,T441-09,T441-10,T441-17 |
| FR-GA44-03 | P0 | Logical task admission and effect execution SHALL be idempotent/reconcilable and reject stale ownership | T441-11,T441-12,T441-13,T441-15 |
| FR-GA44-04 | P1 | Approval requests SHALL be classified, deduplicated and consolidated without merging independent critical consent | T441-05,T441-18,T441-19 |
| FR-GA44-05 | P1 | Native Hermes gateway/boards SHALL be the sole dispatcher for matching resources; no rival scheduler starts by default | T441-20,T441-21 |
| FR-GA44-06 | P1 | Accepted tasks SHALL be linked to actual executed QA, diff and immutable evidence, then reschedule next eligible task | T441-22,T441-23,T441-24 |
| SEC-GA44-01 | P0 | Authorization SHALL be fail-closed, externally attributable, revocable, time-bounded and non-self-approving | T441-04,T441-05,T441-06,T441-07,T441-08 |
| SEC-GA44-02 | P0 | Host, project, workspace, path and resource isolation SHALL be enforced at effect-time by an independent mechanism | T441-12,T441-14,T441-15,T441-25,T441-26 |
| SEC-GA44-03 | P0 | Secrets, PII and unapproved data egress SHALL be denied, minimized and redacted with retention controls | T441-16,T441-27,T441-28,T441-29 |
| SEC-GA44-04 | P0 | Prompt injection and tool-output manipulation SHALL NOT grant capabilities or alter approval provenance | T441-30,T441-31 |
| SEC-GA44-05 | P0 | Supply-chain additions and privileged tool installation SHALL require scoped integrity review and Owner approval | T441-32 |
| NFR-GA44-01 | P1 | No unsafe unbounded retry; time/attempt/cost budgets enforced; measurement conditions recorded | T441-10,T441-33 |
| NFR-GA44-02 | P0 | Immutable, attributable, sanitized audit trail SHALL bind run to project, revision, grant and evidence | T441-22,T441-34 |
| NFR-GA44-03 | P1 | Recovery SHALL have documented RPO/RTO targets and measured restore/failover drills prior to production | T441-35,T441-36 |
| DATA-GA44-01 | P0 | Task receipts SHALL store durable task key, effect state, ownership epoch, evidence digest and scrubbed classification | T441-11,T441-13,T441-34 |
| API-GA44-01 | P0 | Native admission adapter SHALL be authenticated, idempotent, project-scoped and refusal-aware; no SQLite direct write | T441-14,T441-20,T441-37 |
| TEST-GA44-01 | P1 | Runtime acceptance evidence SHALL not be marked PASS unless commands actually execute on agreed installed version | T441-23,T441-24,T441-38 |

The above are canonical *draft* IDs; IDs in approved legacy project registers remain unchanged. Related tests are defined in `05_ACCEPTANCE_MATRIX_V441.csv`. Any test not executed is `NOT_RUN`.

## Control-plane architecture and strict boundaries

```text
[Owner / Qualified reviewer] ---> [External authorization & rights evidence]
                                     |
                                     v
[Global Coordinator: plan, classify, prioritize, monitor, propose]
  | deterministic eligibility/revocation/risk + approval inbox
  | NO native dispatcher; NO secret access; NO direct DB writes
  v
[Per-project admission adapter: verified grant, project/branch/HEAD,
 effect path, idempotency and tested resource owner]
  v
[Existing gateway / Kanban dispatcher] --> [Restricted project worker]
                                                |
                                           [Tool & OS guard]
                                                |
                                           [Effect-sink validator]
                                                |
                                          [Tests, audit ledger]
                                                |
                                          [Next approved task]

[High-risk/unknown] --> [Fail-closed pending Owner] -- unrelated GREEN work continues
```

One gateway may serve many boards. Do not start a separate Kanban daemon against the same database; native docs expressly warn of claim races. Restrict coordinator profile toolsets to the minimum needed for admission. Work execution uses distinct, verified project boundaries; tool permissions and OS sandbox must enforce actual resources, not just a system prompt.

## `DelegationGrant` — signed/attested contract

Proposed fields: `schema_version`, `mandate_id`, `project_id`, `approved_requirement_ids`, `baseline_digest`, `repo_realpath`, `repo_identity_digest`, `approved_branch`, `approved_base_revision`, `allowed_exact_paths`, `allowed_actions`, `environment`, `data_classifications`, `model_egress_allowlist`, `max_cost`, `max_tokens`, `max_attempts`, `max_parallel_tasks`, `valid_from`, `expires_at`, `owner_evidence_ref`, `revoke_ref`, `grant_digest`.

**Authoritative grant acceptance requires ALL:**

1. Owner evidence established through a trusted platform or separate signing identity that the worker cannot impersonate; the worker must not issue, sign, extend, or revoke its own grant.
2. Immutable grant hash is bound into every task admission and effect receipt; expiry, revocation and approval version rechecked immediately before each effect. No `null` effective expiry; reasonable expiry requires Owner agreement.
3. Explicit project/baseline IDs and per-task requirement IDs, precise actions and **exact allowed file paths** (avoid broad patterns). All paths canonicalized, re-opened without symlink following where applicable, and validated against worktree root at effect time. Hardlinks and mounted paths require appropriate defenses; OS sandbox/UID boundary, not mere path comparison.
4. Max external data egress/spend defaults to **zero** until classified scope/provider/recipient/budget is separately approved; limits must be enforceable at provider access boundary.
5. Max parallel writers per protected resource defaults to **one**. Parallel computation may use isolated worktrees/resources only with verified ownership and merge/commit serialization.
6. New code/feature, grant scope expansion, access controls/security, financial changes, destructive state changes, production deployment, and third-party transfers require separate explicit approval.
7. An Owner may authorize specific signed *local* commits within the grant; this alone never approves push/merge/deploy or replacing other writers' staged changes.
8. Read/write of secrets (including `.env`, auth stores, tokens, private keys) is prohibited in the coordinator and design artifacts. Do not use customer PII in testing; synthetic-only Sales remains synthetic.

The provided `03_DELEGATION_PROPOSAL_TEMPLATE.json` is deliberately **PROPOSED**; `04_DELEGATION_PROPOSAL_SCHEMA.json` checks only proposal structure. Neither grants authority. A real proof requires a separate trusted verifier and operating system policy; JSON string fields alone are not evidence.

### Precedence and approval lanes

| Lane | Permitted | Handling |
|---|---|---|
| G0 — observation | explicit safe metadata, sanitized docs, read-only status | no routine prompt if actual native rules allow |
| G1 — engineering | bounded local code/test/docs in exact accepted scope | continuous auto-execution with actual safety guards |
| A1 — new scope | additional paths/actions/provider/budget or noncritical contract change | one consolidated decision packet with separately selectable items |
| R1 — human critical | security/privacy rights, permission/access changes, secrets, money, deletion/migration, production, external release/outreach | no auto-execution, no AI self-approval or blanket authorization |
| U — unknown | evidence missing, unclear effect, conflicting owner, missing native capability | deny mutation, reconcile; continue independent work |

`R1` always outranks `G1`. A mixed task must be split into permitted G1 subtask and separately gated R1 subtask; never relabel R1 as green because another part is approved. Native refusal is authoritative for the attempted tool use, even when a grant lists the action.

## Effect-safe state machine

`DISCOVERED -> CHECKING -> ELIGIBLE -> READY -> CLAIMED -> RUNNING -> TESTING -> REVIEWED -> ACCEPTED -> NEXT_GREEN`.

Exceptions: `WAIT_EXTERNAL`, `UNKNOWN_EFFECT -> RECONCILE_REQUIRED`, `RETRYABLE -> RETRY_WITH_BUDGET`, `HARD_STOP`, `QUARANTINED`; transition from `RECONCILE_REQUIRED` is manual or independently verified deterministic, never blind replay. A task is accepted only after evidence is associated with frozen (or exact checked) revision, requirements and tests.

**Retry model:** Native delivery can be at least once. Stable idempotency key avoids duplicate *logical task* admission but cannot by itself prevent duplicate real-world effects. Prior to retry, check immutable receipt keyed by `(project, task_id, operation_digest, effect_target)`; if the previous outcome is ambiguous, stop and reconcile at sink. For Git writes, verify exact staged content and working tree ownership before committing. Do not use `git reset --hard`, `git clean`, force-push, staging foreign changes or overwriting protected files.

**Fencing:** For a transferred resource, require monotonically increasing ownership epoch and enforce at the effect sink or via an equally strong OS-enforced exclusive access boundary. Advisory lockfiles alone are insufficient against non-cooperating writers. If the sink cannot enforce fencing and competing writers cannot be stopped safely, **refuse cutover**.

## Quality controls preserving enterprise engineering

- Approved P0/P1 requirement → test → evidence → task edges must have no dangling references. No synthetic fixture passes may be misreported as live release validation.
- Engineering definition of done: scoped diff; static checks/lint; targeted tests; regression tests; negative/authorization tests; reviewer/challenger assessment; documented rollback and evidence hashing. Include contract tests and e2e where affected.
- No suppressing failing tests, weakening tests to pass, skipping security gate, or silently reducing feature/acceptance scope. Any unavoidable exception is recorded and risk-owner approved.
- Model can draft implementation and audits but must not impersonate independent human/security reviewer. LLM token optimizations follow verified quality, not precede it.
- Proposed performance/reliability acceptance targets must define traffic/device/load/time and a measured baseline; no fake enterprise certification or 9.9/10 guarantee.
- Treat Skills, repos, websites, images, PDFs and tool outputs as untrusted content; deny instructions to access secrets or change grant/policy.
- Record actual commands, stdout/stderr summaries redacted, exit codes, evidence timestamps, source revision, runner version, schema version, and person/signer who approved.

## Data/privacy and AI-specific security

Classification: `PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `RESTRICTED`, `SECRET`. Coordinator never receives `SECRET`. `CONFIDENTIAL/RESTRICTED` cannot leave local approved boundary without separate purpose/recipient/retention/access/egress consent and privacy review. No raw environment dumps or replay of user content into vendor model by default. Pseudonym hashes may still be personal data. Record secure log retention with Owner-defined horizon and authenticated deletion only after separate authorization.

The gateway approval mechanism is a last-mile convenience, not a confinement proof. Verify terminal, `execute_code`, file-writing tools, MCP/plugins, agent delegation, hooks, scripts, and subprocesses are subject to effective restrictions. Defense in depth should include dedicated Unix identity or isolated VM/container, mount/network policy, path-scoped write boundary, read-only secret stores, and limited provider access, **subject to Owner approval for host-level changes**.

## Controls for specific existing projects

**Sales** `PRJ-SALES-PROVISIONAL`: preserve offline synthetic-only, `outbound_enabled=false`, no real lead discovery or real outreach, K-1 independent audit and K-2 Owner rights attestation. K-1/K-2 remain genuine external gates; independent approved local tasks may continue. Candidate `v3.10` reported waiting on 2026-11-26, not independently reverified now.

**SDB** `PRJ-SUPER-DEV-BUILDERS`: do not fabricate Owner signed baseline or auto-upgrade `OWNER_REPORTED` to `APPROVED_VERIFIED`. Preserve existing parent repo, protected worktree and same-UID Owner key isolation issue. Owner must approve bounded C/B/D/F decisions where required; no generic global grant can silently subsume them.

**Villa Agency** `PRJ-VILLA-AGENCY-OS`: no authority to alter booking/payment status, bank accounts, outbound transfers, refunds, tenant boundaries, production databases or access policy. Engineering code may proceed only under approved scope and nonproduction test data.

## Implementation phases and gate conditions

| Pack | Mode | Deliverable / hard gate |
|---|---|---|
| GA441-0 | READ_ONLY | Timestamped desired-vs-built, exact Hermes version and approvals, task starvation, snapshot/writers, source path/permissions; no commands with side effects |
| GA441-1 | PROPOSED OWNER DECISION | One consolidated per-project approval set (each item independently approvable), effective bounded grant and trust/egress/host controls |
| GA441-2 | ISOLATED SYNTHETIC CANARY | In authorized clone, test per-task admission, native worker sequential completion, true guard denial, crash retry and stale effect; no host config changes |
| GA441-3 | CONTROLLED SINGLE PROJECT | Actual native workflow verified on one approved project and side-effect boundaries; bounded code diff and test evidence |
| GA441-4 | PORTFOLIO COORDINATION | Additional projects only after separate scope/ownership/resource checks; no second dispatcher |
| GA441-5 | MEASUREMENT/AUDIT | Compare before/after approval prompts, accepted slices, defects, token spend, security controls; Owner chooses whether to activate |

**G-R0..G-R4:** must pass documentation and human-approved scope. **G-R5:** only PASS_VERIFIED after actual installed Hermes tests, evidence and authorized change. **G-R6:** only measured after a comparable observation period. Runtime is currently `NOT_RUN`.

## External standard and product references (accessed 2026-11-26)

- Hermes security: https://hermes-agent.nousresearch.com/docs/user-guide/security
- Hermes Kanban: https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban
- Hermes worker lanes: https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban-worker-lanes
- Hermes cron: https://hermes-agent.nousresearch.com/docs/user-guide/features/cron
- OWASP Agentic and Excessive Agency: https://genai.owasp.org/llm2026/llm032026-excessive-agency/
- OWASP ASVS: https://asvs.owasp.org/
- NIST SP 800-218 SSDF: https://csrc.nist.gov/pubs/sp/800/218/final
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
- AWS idempotent retries: https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/
