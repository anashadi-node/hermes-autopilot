# GA44-AUDIT-02 — Independent-style desk and mechanical double audit

**Date:** 2026-11-26 Asia/Jakarta  
**Scope:** original `HERMES_GLOBAL_AUTOPILOT_V4_4_RESEARCH_AND_HANDOFF.zip` (5 members), V4.3 proposal for contrast, historical Project evidence, public Hermes and assurance references.  
**Mode:** `BROWNFIELD_RECOVERY -> CHANGE_ONLY`  
**Verdict on original V4.4:** `FAIL` for enterprise build handoff; `NOT_RUN` for live Hermes validation.  
**Verdict on revised V4.4.1:** conditional `PASS_DOCUMENT` only if mechanical checks in attached JSON pass; runtime `NOT_RUN`, global activation `BLOCKED`.

## Audit method and independence

- Pass A: direct source reading of ZIP members; compare statements to current Hermes documentation and Project historical evidence.
- Pass B: adversarial desk review of approval bypass, covert egress, split-brain, stale worker, corrupted result, unsafe retry, false test pass and degraded runtime.
- Pass C: automated structural checks on the revision and **synthetic policy-model unit tests only**.
- Pass D: **NOT PERFORMED**: external security specialist, authenticated Owner decision, current installed Hermes inspection, operating system boundary test, native runtime, actual end-to-end developer task.

A second simulated reviewer is not an independent human audit. `PASS_DOCUMENT` never certifies implementation, compliance, bug-free execution, or enterprise operational readiness. All numeric targets are proposals until measured.

## Verified source facts, limits

**Source facts (file content verified, runtime not reproduced):**
- V4.4 original lines 21–23 define scoped autonomy rather than unconditional execution.
- V4.4 original lines 91–129 use a proposed `DelegationGrant` with `expires_at: null`, `cost_cap: null`, wildcard-capable path globs, and `max_parallel_tasks: 2`; nulls are documented but no enforceable default or revocation mechanism is specified.
- V4.4 original lines 133–145 define eligibility informally, not a validated machine contract bound to every side effect.
- Original `GA44_ACCEPTANCE_TESTS.csv` has 24 rows, all `NOT_RUN`; IDs `FR-GA44-03`, `FR-GA44-04`, and `SEC-GA44-01..03` are referenced but not normatively defined in the design. Source grep and CSV checks show missing definitions.
- Original `GA44_MECHANICAL_AUDIT.json` checked unique IDs, count and file presence; it did **not** check requirement reference integrity, source contracts, security boundary feasibility, or implementation.
- Hermes official Kanban documentation describes a gateway-embedded dispatcher and warns that running a standalone dispatcher against the same kanban DB is unsupported: https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban
- Hermes official security documentation states `approvals.mode: smart` is a command approval behavior, `mode: off`/YOLO bypasses prompts; security must not depend solely on generated terminal commands: https://hermes-agent.nousresearch.com/docs/user-guide/security
- Hermes official docs describe native cron no-agent jobs and worker/task lifecycle: https://hermes-agent.nousresearch.com/docs/user-guide/features/cron ; https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban-worker-lanes
- Historical sales and SDB results are **project reports**, not proof of current host behavior.

## Issue register — original V4.4

| ID | Severity | Evidence | Failure mode | Correction in V4.4.1 | Runtime verification |
|---|---|---|---|---|---|
| AUD-01 | HIGH | CSV vs MD IDs | Five requirement IDs are orphan references; test coverage is misleading | Canonical register and mechanical cross-reference | NOT_RUN |
| AUD-02 | HIGH | V4.4 grant | `expires_at` and `cost_cap` nullable with incomplete default decision | Mandatory expiry; zero external spend/egress by default; external verification required | NOT_RUN |
| AUD-03 | BLOCKER for activation | V4.4 grant/approvals | Grant and signature provenance cannot be proven by strings or in-agent signer | Trust verifier must live outside worker authority; fail closed if missing | NOT_RUN |
| AUD-04 | HIGH | path globs, repo fields | Symlink, hardlink, `..`, TOCTOU, branch/root drift could bypass planned scope | Exact paths; canonical identity and pre-effect revalidation; OS sandbox and checked staging required | NOT_RUN |
| AUD-05 | BLOCKER for activation | Native tool safety | Smart approvals and prompt rules are not an OS sandbox; `execute_code`/tools may cause indirect effects | Enforce capability controls at tool and OS boundaries, not language alone | NOT_RUN |
| AUD-06 | HIGH | default concurrency=2 | Shared Git/index/worktree or SQLite mutation conflict | One worker per protected resource until demonstrated isolated and fenced | NOT_RUN |
| AUD-07 | HIGH | epoch mentioned | Fencing described but not bound to each effect sink; late worker may write | Mutating sink must reject stale epoch / isolation evidence; otherwise keep current owner | NOT_RUN |
| AUD-08 | HIGH | idempotency description | Queue dedup not equivalent to exactly-once irreversible side effects | Pre/post-effect receipt ledger, ambiguous effect RECONCILE_REQUIRED, no blind retry | NOT_RUN |
| AUD-09 | HIGH | fail/retry prose | Incomplete crash/restart, partial writes, rollback integrity and retry budgets | Transaction-level state, bounded attempts, failure matrix and backout | NOT_RUN |
| AUD-10 | HIGH | human gates | `A1` consolidated exception could be misread as blanket approval; high-risk gates still unresolved | Per-item grant, explicit decision owner, gate precedence, never auto-approve K-1/K-2 | NOT_RUN |
| AUD-11 | HIGH | external LLM models | Data egress/PII/secret redaction insufficiently specified in full pipeline | Classification, per-provider egress grant, safe logging, no secret access; offline default | NOT_RUN |
| AUD-12 | HIGH | test plan | 24 scenario descriptions without oracle, runner, revision binding or measured tests | Expanded test register, synthetic negative runner, required native integration matrix | NOT_RUN |
| AUD-13 | MEDIUM | downstream handoff | No clear proof that next task is from same approved baseline / avoids quality regression | Gate every task through requirement → test → evidence → next task; P0/P1 test links | NOT_RUN |
| AUD-14 | HIGH | portfolio-wide change | V4.2 full source unavailable; V4.4 could conflict with already authorized baseline | No silent supersession; maintain legacy until per-project signed/attributable reconciliation | NOT_RUN |
| AUD-15 | HIGH | setup/monitoring | No actual RPO/RTO, alert ownership or kill-switch operational test | Propose RPO/RTO with validation owner, heartbeat, kill-switch drill in future phases | NOT_RUN |
| AUD-16 | HIGH | supply chain | Package scripts/plugins can alter host or introduce prompt injection | Pin/verify dependencies, review skill content, no unreviewed marketplace installs | NOT_RUN |
| AUD-17 | MEDIUM | performance promises | P95, cost and acceptance latency not supported by observed benchmark | Hypothesis metrics only, measure matched baseline and after | NOT_RUN |
| AUD-18 | HIGH | audit model | `PASS_DOCUMENT` from shallow lint could be confused with verified production autonomy | Separate `PASS_DOCUMENT`, `PASS_SYNTHETIC`, `PASS_VERIFIED_RUNTIME`, `BLOCKED` | NOT_RUN |

**Severity discipline:** `BLOCKER` here means do not activate or deploy global permissions in the absence of enforcement. It does not forbid read-only diagnosis or a separate bounded implementation plan. High issues in the *original* are addressed at specification level only: no runtime issue is declared fixed.

## Core safety invariants (non-waivable by AI)

1. `DENY > EXPLICIT HUMAN CRITICAL > PROVEN ALLOWED ENGINEERING > UNKNOWN`. Unknown cannot become GREEN by LLM inference.
2. Valid approval provenance cannot be written, self-signed or overwritten by the working agent; a trusted verifier/Owner independently controls it.
3. Project ID, repo/worktree identity, branch/base commit, grant digest, task ID, path and resource ownership are rechecked **at mutation time**, not only before dispatch.
4. The global coordinator is not a second Kanban dispatcher; it uses existing native ingress only with proof of single-writer ownership.
5. If a side-effect sink cannot enforce epoch/isolation or cannot reconcile unknown effects, no ownership cutover and no automatic retry of irreversible action.
6. Allowed local engineering does not authorize secrets, external egress, production changes, financial actions, data deletion, identity changes or security policy modifications.
7. Independently verifiable task acceptance and regression evidence are mandatory. A successful LLM response or passing syntax check is insufficient.
8. An unanswered platform approval stays denied/blocked; no YOLO, mode-off, general allow-always, fallback tool or translated shell workaround.

## Evidence-based conclusion

V4.4 is a **promising proposal, not a proven full-autopilot system**. V4.4.1 corrects structural gaps and makes the acceptance boundary explicit. To earn a runtime PASS, complete Stage 0 read-only inspection and then an **Owner-approved isolated canary** through real installed Hermes (including verifier, sandbox, native scheduling, kill switch and failover drills). Preserve Sales K-1/K-2, SDB Owner trust, and Villa finance controls. Do not assign arbitrary scores or promise zero future defects.
