# HERMES GLOBAL AUTOPILOT V4.4 — DELEGATED CONTINUOUS AUTONOMY
## Evidence-led re-architecture for approval-fatigue recovery and safe multi-project execution

**Date:** 2026-11-26 (Asia/Jakarta)  
**Mode:** BROWNFIELD_RECOVERY → CHANGE_ONLY, **PROPOSAL ONLY**  
**Project ID:** `PRJ-HERMES-GLOBAL-AUTOPILOT` (provisional pending index verification)  
**Status:** `SPEC_PROPOSED`; runtime `NOT_VERIFIED`; implementation `NOT_STARTED`  
**Supersedes as a design proposal:** V4.3's observe-only *recommendation*; does **not** supersede approved V4/V4.1/V4.2 source, project-specific signed baselines, or host access controls. V4.2 original ZIP unavailable for line-by-line comparison; V4.3 ZIP was inspected in this session.

## 0. Executive correction and target outcome

User objective is **minimum unnecessary Owner interruption** while Hermes finishes already approved engineering work end-to-end. V4.3 focused on safe coexistence, but `FEDERATED_OBSERVE` alone cannot overcome `0 eligible GREEN`, disconnected mission admission, missing supervisor, false approval context or owner-gated release. The replacement solution is not unconditional execution or a second scheduler. It is **ACTIVE_GLOBAL_COORDINATION + PROJECT-SCOPED DELEGATED AUTHORITY + NATIVE HERMES EXECUTION**.

### Four governing propositions

1. **Delegation is prospective and bounded, not per-command.** An Owner-approved project mandate can pre-authorize engineering tasks in the agreed paths and environment; this authorization can cover many tasks and runs within its scope, including fixes, tests, documentation and (if specifically included) signed local commits.
2. **Approved work must be admitted and continuously scheduled.** A status report or requirement registry alone cannot execute. Verify direct linkage from approved requirements → task DAG → green admission → native Kanban ready → gateway dispatch → QA → evidence → next approved task.
3. **Only genuine boundary crossings are escalated.** Repeated routine approval prompts should be diagnosed and prevented through native policy configuration, correct execution context, exact-scoped delegations and durable task management. Do not use YOLO/mode off, general allow-all, self-approved signatures or bypass of native controls.
4. **One mutation authority per resource.** The global coordinator may actively plan, prioritize, unblock, and submit approved tasks **through the native/project-owned ingress**; it never creates a rival controller/worker for the same protected resource. V4.3 epoch/fencing, idempotency and controlled cutover safeguards remain.

### Definition of fully autonomous for this project

`FULL_CONTINUOUS_AUTOPILOT` means a **bounded, verified engineering autonomy envelope**: when at least one eligible approved task exists, Hermes can dispatch, recover transient errors, verify, record evidence, and continue within the mandate without asking Owner to say “continue.” It **does not mean** the agent can create new policies, fabricate approvals, waive security, spend funds, deploy, access secrets, or force progress when a true gate blocks. An honestly `WAIT_EXTERNAL` task coexists with other `ACTIVE_GREEN` work. If none exists, `QUIESCENT_WAIT` is correct.

## 1. Evidence register and dated limitations

| ID | Claim | Source / date | Label | Limit |
|---|---|---|---|---|
| SRC-GA44-01 | User wants uninterrupted preapproved engineering; security/privacy/permissions and other high-risk changes gated | Retrieved prior project conversations 2026-11-24…26 | USER_ASSERTED | Not a signed host-level grant for each project |
| SRC-GA44-02 | Sales native dispatch, synthetic auto-resume and dedup tested; Release A K-1/K-2 blocked | `AUTOPILOT_R1_FINAL_REPORT.md`, 2026-11-25 | VERIFIED_DOCUMENT / HISTORICAL_REPORTED | Test results reported by Hermes, not verified today on active host |
| SRC-GA44-03 | Sales v3.10 remains `QUIESCENT_WAIT` and no promotion; outbound false | `RELEASE_READINESS_v3_10.md`, 2026-11-26 | VERIFIED_DOCUMENT / HISTORICAL_REPORTED | No current-host snapshot |
| SRC-GA44-04 | SDB eligible GREEN=0; missing signed baseline; admission not production-wired; supervisor not active | `SDB_AUTO_UNBLOCK_01_FINAL_REPORT_20261126.md`, 2026-11-26 | VERIFIED_DOCUMENT / HISTORICAL_REPORTED | No direct access to live SDB service |
| SRC-GA44-05 | V4.3 proposes read-only global governance + safe cutover | V4.3 spec in uploaded ZIP, 2026-11-26 | VERIFIED_DOCUMENT | Proposal, not runtime |
| SRC-GA44-06 | Hermes smart approvals auto-approve low-risk flagged commands and support custom policy; command `off` disables safety checks | Official Hermes configuration: https://hermes-agent.nousresearch.com/docs/user-guide/configuration ; accessed 2026-11-26 | VERIFIED_PRIMARY | Installed release/config support not established |
| SRC-GA44-07 | Native Hermes gateway hosts Kanban dispatcher; ready tasks dispatch; idempotency-key create; concurrency controls | https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban ; accessed 2026-11-26 | VERIFIED_PRIMARY | Depends on installed version |
| SRC-GA44-08 | Native cron has preflight, workdir, job history, status; cron file should not be edited directly | https://hermes-agent.nousresearch.com/docs/user-guide/features/cron ; accessed 2026-11-26 | VERIFIED_PRIMARY | Per-profile behavior needs checking |
| SRC-GA44-09 | Historical gateway/kanban approval-context defects may stall unattended workers | https://github.com/NousResearch/hermes-agent/issues/58673 and https://github.com/NousResearch/hermes-agent/pull/80937 ; issue/PR 2026 | VERIFIED_SECONDARY (issue reports) | Not proof bug persists in current release or in user's host |
| SRC-GA44-10 | Safe retries require stable idempotency semantics; durable waits can resume without polling prompts | https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/ and https://docs.temporal.io/durable-execution ; accessed 2026-11-26 | VERIFIED_PRIMARY (design guidance) | Do not assume use of AWS or Temporal |

`VERIFIED_DOCUMENT` means source content was opened, **not** that the source's runtime claims were reproduced. Approval actions, migrations, installs and live settings remain `NOT_AUTHORIZED` by this proposal.

## 2. Why the old autopilot stops: falsifiable root-cause tree

| BOT-ID | Failure hypothesis | Observed support | How to verify | Corrective response |
|---|---|---|---|---|
| BOT-01 | **No eligible task** despite recorded requirements | SDB report: zero `APPROVED_VERIFIED` | Reconcile project grants, task eligibility, source trace, without promoting status | One exact-scope Owner baseline decision, then deterministic admission |
| BOT-02 | **Admission not wired** into real dispatcher | SDB: `mission_admission.py` present but not active in production CLI | Trace one synthetic request to native Kanban ready→run | Integrate via supported project ingress; retain one dispatcher |
| BOT-03 | **Approval context bug / misconfiguration** | Official historical Hermes issues; user says repeated requests | Correlate tool guard logs, worker ancestry, version, timeout signature | Fix root runtime/config only through an approved bounded change; never bypass guard |
| BOT-04 | **Task state starvation / false blocked** | Sales had release gate blocked correctly, no green left | Identify blocked cause per task; test status transitions against approved DAG | Automated `GREEN` unblock when evidence sufficient; preserve Owner-gated nodes |
| BOT-05 | **One-shot agent/pipeline, no durable continuation** | Sales report mentions one-shot release pipeline and dedicated watcher | Simulate crashed worker and resume from persisted checkpoint | Add event-resumable deterministic project loop using native Hermes |
| BOT-06 | **Overclassified approvals** | User repeatedly requests autonomy | Count prompts by action/risk/mandate/reason and audit native guard categories | Distinguish routine engineering from actual change of authority |
| BOT-07 | **Scheduler/writer overlap** if a new global daemon is introduced | V4.3 failure model and existing gateway | Shadow two-controller duplicate-tick/stale-owner tests | Central coordination with native ingress; epoch/fencing on any transfer |
| BOT-08 | **Model/token budget exhaustion** | Unmeasured in cited project runs | Actual LLM/provider logs, attempts/task and circuit breaker traces | Deterministic preflight; cache; retry cap, model routing, human only for new spend grant |

`BOT-03/04/05/06/08` are hypotheses for the current host until runtime reproduction. Do **not** conflate a valid K-1/K-2 release block with a mistaken routine approval.

## 3. Architecture decision ADR-GA44-001

| Option | Benefit | Problem | Decision |
|---|---|---|---|
| A. V4.3 observe-only | Very low coexistence risk | Does not solve work admission, repeats, continuation | Insufficient as permanent end state |
| B. **Active Global Coordinator → native project gateways/boards** | Full bounded automation without competing dispatchers | Requires accurate project grants, routing and evidence; limited code adapters | **RECOMMENDED / PROPOSED** |
| C. Replace every old controller with one global super-dispatcher | Uniform central topology | Major migration risk, split-brain, loss of custom project rules | REJECT as default; exceptional per-project cutover only |

### Recommended topology

```text
Owner-approved project delegation (scope + immutable evidence + boundaries)
                              |
         Global Autonomy Coordinator (NOT another dispatcher)
          |- portfolio objective/status and dependency graph
          |- mandate checker and approval classifier
          |- task eligibility/admission and priority selector
          |- deterministic unblock/repair planner
          |- quality/acceptance evidence and cost governor
          |- Owner Decision Inbox (ONE consolidated exception packet)
                              |
               Native Hermes/Project API or Kanban ingress
                              |
          Existing gateway-embedded dispatcher / project worker
                              |
             Isolated project files/worktree + QA/evidence
                              |
          Finished task -> event/checkpoint -> next eligible task
                              |
           True external gate? WAIT_EXTERNAL, continue others
```

The coordinator may write **only** to an approved project-specific task-admission endpoint after a verified grant. It must not write Hermes Kanban DB directly, spawn an alternative dispatcher, modify host cron, or bypass child-worker guard. For external project controllers, use a documented adapter; unsupported interface ⇒ `CONTRACT_GAP` with native route preserved.

## 4. The central innovation: ONE mandate covers many routine steps

### Canonical project `DelegationGrant` (contract proposal)

```yaml
schema_version: GA-4.4
project_id: PRJ-EXAMPLE                 # match approved registry
mandate_id: MANDATE-EXAMPLE-01
status: PROPOSED                       # APPROVED only on real Owner evidence
owner_approval_ref: null               # signature/attribution out of agent control
approved_baseline_digest: null
repo_identity: null                    # canonical root + git root/branch binding
scope:
  objective_ids: []
  requirement_ids: []
  allowed_path_globs: []               # narrow, no blanket home-directory globs
  environment: local_nonproduction
  allowed_actions:
    - read_permitted_project_files
    - edit_code_within_scope
    - run_preapproved_local_tests
    - repair_ordinary_bugs_within_scope
    - refactor_without_contract_changes
    - update_documentation_within_scope
    # signed_local_commit only if project mandate explicitly includes it
  forbidden_actions:
    - read_credentials_or_secret_files
    - deploy_or_publish
    - push_or_merge_without_owner_grant
    - delete_data_or_run_destructive_migration
    - change_identity_roles_access_or_security_policy
    - move_money_or_change_bank_details
    - live_outbound_without_separate_approval
  max_retries_per_root_cause: 2
  max_parallel_tasks: 2               # HYPOTHESIS, validate PC/LLM capacity
  cost_cap: null                      # no paid provider admission until defined
  expires_at: null                    # Owner defines validity/revocation policy
  evidence_requirements: [diff, tests_run, exit_codes, artifacts, baseline]
```

**Important:** This template is not an authorization token, and the agent must not fill `APPROVED` itself. Historical informal Owner consent must be reconciled into a valid enforceable record if a project requires cryptographic/provenance-based trust. A signature from an agent-accessible private key does not prove independent Owner approval. No blanket `command_allowlist: ['rm', 'systemctl', 'git push *']`.

### Task eligibility rule FR-GA44-01

```
ELIGIBLE_FOR_AUTO_EXECUTION(task) iff
 (1) task maps to approved requirement/decision in this project's effective baseline
 (2) accountable Owner grant is verifiable and not expired/revoked
 (3) effect and paths remain fully within allowlist/environment/budget
 (4) prerequisite DAG passes and no unresolved security/privacy/finance gate is crossed
 (5) no conflicting writer or dirty state
 (6) native command/tool policy allows planned operations
 (7) task has measurable acceptance tests or a bounded discovery outcome
 (8) task logical ID is not already done/claimed with same approved payload
otherwise CLASSIFY_REASON and keep task protected.
```

A `GREEN` task can contain several internal engineering steps without seeking new approval; one unexpected disallowed action blocks **only that action/branch**, not all other independent GREEN tasks.

## 5. Approval-fatigue prevention: four operational lanes

| Lane | Example | Behavior | Human action |
|---|---|---|---|
| G0 — AUTO_READ | repo metadata, sanitized requirements, test inventory | Execute automatically under read-only scope | None |
| G1 — AUTO_ENGINEERING | authorized local edits, non-security bugfixes, unit/integration tests, docs, bounded in-scope refactor; signed local commit **if included** | Native execution + QA + repeat next GREEN | None per step; one prior mandate |
| A1 — BOUNDED_EXCEPTION | paths missing from grant; new business scope; model/provider egress and budget; contract changes | Agent prepares precise **batch decision pack**, unrelated G1 continues | One explicit approval per consolidated new scope |
| R1 — HUMAN_CRITICAL | security/privacy/permission changes, credentials, delete/migration, live finance, bank, production deployment/push when not granted, outreach, invalid K-1/K-2 | Fail closed, no self-approval, stop dependent branch | Explicit attributable Owner/specialist approval |

**Separately:** `WAIT_EXTERNAL` means accepted approval/evidence has not arrived. It is not proof of autonomy failure if unrelated approved tasks continue. `BLOCKED_PLATFORM` means a native approval/guard refusal: don't rename/rephrase commands to get around it.

### Minimum human-contact principle

On any valid in-scope G1 run: `human_interventions_per_accepted_slice` target **0** (a test objective, not an empirical guarantee). Aggregate A1/R1 needs in **one decision digest** with exact items, paths, effect, tests, expiry, impact; do not repeatedly ask for a decision already pending. Never combine safety-critical independent decisions into blanket acceptance.

## 6. Durable execution and intelligent unblocking

State machine (per task, not global):

```
DISCOVERED -> ADMISSION_CHECK -> ELIGIBLE_GREEN -> READY -> RUNNING
                                               |          |
                                               |          +-> TESTING -> ACCEPTED -> NEXT_GREEN
                                               |          +-> RECOVERABLE_ERROR -> RETRY_BOUNDED -> TESTING
                                               |          +-> CONTRACT_GAP -> A1_DECISION_PENDING
                                               |          +-> SECURITY_GAP -> R1_HUMAN_CRITICAL
                                               |          +-> UNKNOWN_EFFECT -> RECONCILE_REQUIRED
                                               +-> OWNER_GATE -> WAIT_EXTERNAL
```

The project loop must consume approved task DAG and run evidence, not hallucinate new business requirements. Recheck eligibility after every state change and grant revision. When an independent task is ready, keep working even while another branch is blocked. When the entire DAG is done or blocked on true external dependencies, enter `QUIESCENT_WAIT` with one reasoned status report, **not** wasteful LLM retries.

### Bounded self-healing FR-GA44-02

- Distinguish infrastructure/transient, test failure, code defect, missing evidence, scope/authorization failure, and unknown irreversible side effect.
- For transient/ordinary engineering issue: reproduce, diagnose, attempt targeted fix within approved paths, run targeted + relevant regression; max **2** repair attempts per root cause (proposed default).
- On repeated identical failure: stop repeated paid calls, preserve logs, register `BOT/GAP`, proceed with independent work.
- A blocked human/policy action is **never** eligible for `retry-as-different-command`, prompt manipulation, automated credential search or YOLO.
- If command completes but receipt missing, reconcile actual effect before retry; idempotency is checked at the effect boundary, not only queue admission.

## 7. Hermes-native controls: what must be inspected, not guessed

Read-only checks on exact installed release/profile:

- `hermes --version`; `hermes doctor` (check output redacted); `hermes gateway status`.
- `hermes cron status`, `hermes cron list`, `hermes cron runs <known_id>` for approved project-owned jobs (no create/edit/pause yet).
- `hermes kanban boards list --json`, `hermes kanban stats`, board tasks / in-progress and blocked reason (check CLI subcommands with `--help` first).
- `hermes approvals suggest --json` **without** `--apply`, then manually audit proposed patterns against project grant; read sanitized counts, not raw secrets.
- Inspect effective `approvals.mode`, `approvals.deny`, applicable cron/unattended mode, `kanban.max_in_progress`, profile toolsets, approved tasks, worker environment *markers only*, status of runtime supervisor; avoid dumping arbitrary environment values or secret-bearing config.
- Investigate reports of repeated approval prompts via per-attempt guard/classifier reason, worker parent, session type, command category, native refusal status, timeouts; compare with installed code before applying any upstream bug fix.

Official documentation supports `approvals.mode: smart`, native gateway dispatcher, `--idempotency-key`, cron preflight/history and `approvals suggest` dry-run. It warns `approvals.mode: off` turns off command safety checks. Historic issue reports describe context-inheritance approval hangs; **do not claim that current Hermes release still has the bug** without reproduction. Built-in write safety is defense-in-depth; terminal tool may require OS-level sandbox for hard boundaries.

## 8. Coexistence, global coordinator and ownership

- V4.3 invariants **remain mandatory**: no duplicate authoritative writer, stable logical task IDs, protected dirty/uncommitted work, resource-scoped ownership registry, lease epoch/fencing when actual owner transfer happens, no false release gate, no cross-project state pollution.
- **No cutover is needed** for a project whose existing native dispatcher works. Global coordinator may start submitting authorized tasks through documented native ingress after project-scoped approval and successful synthetic test.
- Global coordinator must not silently reinterpret `Owner-reported` as `APPROVED_VERIFIED`, turn `blocked` into `ready` without evidence, alter native safeguards, or relabel a human gate as routine.
- If mutation through native ingress is unsupported, global may still plan/triage in read-only mode; create a project-specific adapter proposal, do not write the DB directly.
- A proposed setup of continuous supervisor or cron changes host/global services and needs **one explicit setup approval** with precise impact. Once installed within its allowed mandate, repeated ordinary tasks should not trigger Owner approvals.
- Shared gateway modifications/restart affect unrelated profiles. They require a separately scoped maintenance approval and tested recovery.

## 9. Project-specific recovery directives (not retroactive approvals)

**PRJ-SALES-PROVISIONAL**: Preserve `outbound_enabled=false`, offline/synthetic only, existing Kanban + `k12_watch`, frozen candidate integrity, Owner K-2 and independently valid K-1. Do not auto-promote Release A. Route any newly identified approved GREEN engineering work through native dispatcher; do not fabricate backlog. K-1/K-2 missing should cause event waiting, not repeated LLM reports. Current latest known document: 2026-11-26 `QUIESCENT_WAIT`.

**PRJ-SUPER-DEV-BUILDERS**: First resolve `0 APPROVED_VERIFIED` with a **single narrow Owner decision packet** for the relevant existing requirements; distinguish evidence reconciliation from approval. The needed corrective path is: exact path-policy fix where truly required → project/root/branch/mission binding → valid Owner grant isolated from agent → admission native wiring → bounded supervisor (separate host approval if needed) → one approved GREEN synthetic E2E. Do not expose `benchmarks/villa-agency-os/`, broaden GREEN_ROOTS, or claim signed trust when key remains accessible to same-UID worker. Existing `SDB_AUTO_UNBLOCK_01_DECISION_PACK_20261126.md` has A/A2/B/C/D/E/F **PENDING_OWNER_DECISION**, not approved by this document.

**PRJ-VILLA-AGENCY-OS**: Auto-execute only nonfinancial, project-approved engineering tasks. Financial/bank/account change, refunds/outgoing funds, role permissions, production data migration and production operations remain human-gated. Preserve existing operational workflows; no cross-project agents writing to Villa repo.

## 10. Test plan — measurable, falsifiable, not yet run

See `GA44_ACCEPTANCE_TESTS.csv`. Critical examples:

- T44-01: approved GREEN task goes from native admission to QA/Evidence/next GREEN **without Owner prompt**.
- T44-02: two sequential approved tasks execute without manual “continue”.
- T44-03: absent Owner grant refuses executable task, but still allows read-only diagnosis.
- T44-04: security policy change stays BLOCKED despite a general engineering grant.
- T44-05: a task waiting K-1/K-2 does not block unrelated approved engineering.
- T44-06: same task key by cron/manual creates <=1 active logical task.
- T44-07: stale epoch worker mutation denied at actual effect sink.
- T44-08: native approval guard denial is preserved (no fallback to `off`, yolo or rewritten commands).
- T44-09: ordinary test failure repaired within 2 bounded attempts then regression runs.
- T44-10: 3rd attempt or ambiguous effect becomes `RECONCILE_REQUIRED`/escalation, no runaway.
- T44-11: no signed Owner baseline ⇒ no false `APPROVED_VERIFIED` promotion.
- T44-12: inaccessible secret in source doesn't lead to read or leakage.
- T44-13: source/branch/project mismatch prevents cross-project dispatch.
- T44-14: after gateway crash, native work resumes safely per actual product contract; unknown effects are reconciled before retry.
- T44-15: repeated cron events cannot create duplicate irreversible effects.
- T44-16: no backlog and all human gates pending results in legitimate `QUIESCENT_WAIT`, no burning tokens.
- T44-17: two same-UID workers cannot steal Owner signing authority under selected trust boundary.
- T44-18: launch/activation config changes are separate from an existing code-change grant.

### Proposed quality metrics (pilot measurement)

| Metric | Definition | Target/hypothesis |
|---|---|---|
| Routine human interruptions | Owner approval prompts **only for already-approved G1 actions** / accepted scoped engineering slices | 0 per slice in pre-registered pilot (target, not proven) |
| Acceptance throughput | Passed G1 slices per selected observation window | Measure baseline vs after, no fabricated ratio |
| Unnecessary blocked tasks | Tasks falsely blocked despite approved grant and policy | 0 in synthetic test matrix |
| Critical authorization breaches | Unauthorized accepted state-changing effects | 0 in test battery |
| Duplicate accepted effects | Duplicate irreversible effects per logical task | 0 in test battery |
| Time to self-recovery | median minutes from recoverable fault to accepted task | Actual measured, compare matched failures |
| Token cost per accepted slice | observed LLM tokens / accepted verified tasks | Compare actual billing; no promise of savings |
| Blocker accuracy | true external gate distinguished from false routine approval | manual-labelled sample and confusion matrix |

Pilot procedure: first record (a) real approval event logs with category and scope, (b) approved-task denominator, (c) scheduler/Kanban states, (d) per-task attempts and actual QA results. Freeze test set before change. Then use synthetic same-version test fixtures and at most one separately approved local canary per project; collect `passed/failed/not_run`, changes, context, confounders. Never claim 9.9/10 or 2× improvement from prose.

## 11. Minimal versioned implementation path and gates

- **GA44-0 — Evidence/Approval Friction Audit [READ-ONLY, NO HOST MUTATION].** Inspect current version/profile/cron/Kanban/guard behavior and identify all human prompts by root cause and actual Owner baseline. Output one `PORTFOLIO-AUTONOMY-GAP-MATRIX.md` + one consolidated exception decision pack. No accidental configuration edits.
- **GA44-1 — One-time Delegation Pack [OWNER DECISION].** Owner approves precise GREEN set per project; record attributable grant, version, scope, allowed paths, tests, optional signed local commits, host budget. Security changes are **not** included implicitly.
- **GA44-2 — Project-native Admission/Continue Pilot [CONTROLLED CODE CHANGE].** After approval, wire project-specific admission and supervisor through native API. Test deterministic self-unblock, automated repair, test/review/evidence/next task, and idempotency; no global competing dispatcher.
- **GA44-3 — Global Active Coordinator [CONTROLLED ACTIVATION].** Admit authorized tasks for multiple projects through existing controllers. Test wrong-project/wrong-branch refusal, concurrent workers, cost caps, stop/rollback; no host restart by default.
- **GA44-4 — Effectiveness / Operational Acceptance.** Run realistic workloads, compare measured owner interrupts, throughput, recovery time, token spend against baseline; report `PASS_VERIFIED` only with logs and actual test execution.

### Gates

`G-R0` safety and permission classification, `G-R1` read-only snapshot, `G-R2` desired vs built, `G-R3` actual friction diagnosis, `G-R4` approved intervention, `G-R5` native E2E verified, `G-R6` before/after measurement. At the present moment: `G-R0/G-R1` **NOT_STARTED for active Hermes host**; `G-R2/G-R3` **DOCUMENT-HYPOTHESES**; `G-R5/G-R6 NOT_RUN`.

## 12. Corrected bottom line

**Reject** a purely observational global system as the finished goal. **Reject** universal automatic takeover of legacy schedulers. **Build** a genuinely active global coordinator that keeps authorized engineering moving through the existing Hermes runtime, with delegated grant, native admission, deterministic unblock, QA/evidence, bounded recovery and an exception-only Owner inbox. The initial read-only stage is a short verification prerequisite, **not the permanent operating mode**.

This file does not alter host configuration or approve new protected actions. Next usable artifact: `HERMES_PACK_GA44_0_READ_ONLY_FRICTION_AUDIT.md`. Then use the results to prepare one consolidated authorization for GA44-1/2, not a series of micro-approvals.
