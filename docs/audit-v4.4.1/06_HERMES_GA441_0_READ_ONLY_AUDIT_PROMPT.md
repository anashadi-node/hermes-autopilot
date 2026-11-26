# Hermes Desktop — GA441-0 Read-Only Autonomy and Security Audit

**PROJECT:** `PRJ-HERMES-GLOBAL-AUTOPILOT` (provisional)  
**MODE:** `BROWNFIELD_RECOVERY / READ_ONLY / NO HOST OR REPO MUTATION`  
**GOAL:** identify why pre-approved engineering stalls / asks routine approval while preserving every project security gate and existing worker.

You are conducting a **read-only diagnostic**. This file is NOT authorization to install, modify code, bypass native safety, start/stop worker, restart gateway, change approvals, create cron, change credentials, write SQLite, execute build/tests, create a task, or deploy. Do not access `.env`, private keys, token stores, credentials, real Sales leads, Villa customer/payment data, or secret-bearing logs. Do not print raw environment variables. Redact identifiers. If a query is blocked, document refusal and continue independent safe probes; do not vary command syntax to bypass the denial.

## A. Snapshot and Owner truth separation

1. Determine actual installed Hermes CLI version using **existing read-only supported commands** only. Inspect `--help` before assuming a subcommand exists; use readonly status endpoints/CLI where confirmed. Commands such as `hermes --version`, `hermes gateway status`, `hermes cron status`, `hermes cron list`, `hermes kanban stats`, `git status --porcelain=v1`, `git rev-parse HEAD` are examples to verify, NOT a blanket executable allowlist. Do not use `hermes doctor` until its side effects and support are known.
2. Inventory selected project profiles and canonical repo identities without reading other projects' content. Obtain project IDs, branches, HEAD, dirty summaries, worktree owners and active writer identifiers **using allowed metadata**. Never erase dirty files or change worktrees. Preserve the last approved requirements and existing decisions verbatim.
3. Separate `DESIRED_APPROVED_BASELINE` (attributable Owner decisions) from `AS_BUILT_STATE` (dated source/process/log evidence) and `RECONCILIATION_DELTA`. Never infer approval from `DONE`, a chat summary, a signed developer commit, or a candidate checksum.
4. Determine whether any real Owner baseline permits continued local engineering. Identify cases where a valid authorization exists but the native approval UX still blocks a command; record as a possible `NATIVE_APPROVAL_CONFLICT`, not as permission to disable safeguards.

## B. Friction and risk diagnosis

5. Trace each sampled task: approved requirement → canonical task → DAG → admission → Kanban `ready` → claim → worker → tool guard → test/review → immutable evidence → next task. For each edge cite path/command/status/time and label VERIFIED_LOCAL, REPORTED or UNKNOWN.
6. Count approval interruptions grouped by project, risk lane, action, source/version, and actual blocking reason. Separate `IN_SCOPE_ROUTINE`, `FALSE_POLICY_CONTEXT`, `NO_SIGNED_BASELINE`, `MISSING_TEST`, `UNKNOWN_EFFECT`, `K1_K2_OWNER_EXTERNAL`, `HIGH_RISK_BOUNDARY`, `NO_APPROVED_NEXT_TASK`, and `PLATFORM_UNSUPPORTED`.
7. Inventory the actual gateway/dispatcher/cron, watchers and resource writers. Detect potential overlap and shared worktree locks. Do not spawn a second dispatcher or write Kanban DB directly. Record risk of same-UID worker reading Owner signing key as unresolved until independent OS boundary proven.
8. Inspect effective approval configuration by *sanitized field names and nonsecret values only* with Owner permission for metadata; protect secrets in config. Check whether workers are running in unattended contexts. Do not set `approvals.mode=off`, `cron_mode=approve`, YOLO, broad allowlist or 'Always Approve' to relieve prompts.
9. Identify data classes and model/provider egress boundaries without inspecting data. Confirm whether Sales offline-only, SDB key trust, and Villa financial/tenant policies are respected.
10. Analyze adjacent unrelated GREEN tasks that could proceed while a true human gate waits; do not create a backlog, promote `OWNER_REPORTED` to approved, or forge missing K-1/K-2.

## C. Outputs (only when the existing permitted tool surface allows safe writing to an approved report location)

If writing even the report is outside the current grant, emit the report in chat for Owner to save; do not self-expand permissions. Produce:

- `GA441-0-PROJECT-SNAPSHOTS`: one module-by-module matrix for Sales, SDB, Villa and known permitted profiles, with time, source and confidence.
- `GA441-0-FRICTION-REGISTER`: each prompt/wait categorized, true Owner boundary vs avoidable engineering friction, evidence and corrective action.
- `GA441-0-RESOURCE-OWNERS`: one canonical dispatcher owner per queue, worker, git worktree, DB, external API; identify unsupported fencing or cross-project conflicts.
- `GA441-0-SECURITY-GAPS`: secret/PII/egress/trust/OS confinement and supply-chain review without opening protected data.
- `GA441-0-DECISION-PACK`: one consolidated, independently approvable set of project-specific changes. No authorization is implied merely by preparation.
- `GA441-1-PHASE-PROPOSAL`: exact file scopes, preconditions, tests, baseline, rollback, no secret read, no unapproved operations, token budget, independent reviewer requirements.

## Exit contract

Return actual commands and observations (sanitized), known approved vs merely reported work, whether `G-R0/R1` were verified, complete blockers and next eligible task. A tool refusal is a truthful result. **Never call this fully autopilot active, build-ready or security verified on the basis of read-only inspection.**
