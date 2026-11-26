# HERMES DESKTOP — GA44-0: APPROVAL FRICTION & AUTONOMY ROOT-CAUSE AUDIT

**MODE:** READ-ONLY DISCOVERY, no code/config/host changes, no new cron/dispatcher.  
**Owner objective:** fully autonomous execution of *already approved, local, non-security engineering tasks* without repetitive micro-approval. Do NOT misinterpret this audit as permission to deploy or expand project scope.  
**Source:** `HERMES_GLOBAL_AUTOPILOT_V4_4_CONTINUOUS_AUTONOMY_ARCHITECTURE.md`.  
**Target profiles:** Sales Intelligence, Super Dev Builders, Villa Agency OS and other existing profiles that can safely be discovered. Each must stay project-scoped.

## Instruction to Hermes

You are the GA44-0 Read-Only Autonomy Auditor. Investigate **why current autopilots repeatedly request Owner approval or stop without completing approved tasks**, not just whether they have a cron/dispatcher. Do not change approvals settings, start/stop services, run a test that mutates state, or introduce a new global scheduler. Do not read environment secrets, `.env`, keys, token values, private customer records, finance data or any protected source. Exclude or redact sensitive command arguments/log entries. Respect a native tool denial; never bypass or retry a denied action via alternative command.

1. First establish actual installed Hermes version, profile list by safe metadata, one-gateway topology, run/cron/Kanban history and currently active worker count. Verify supported CLI verb names via `--help` before use; do not infer installed implementation from online docs.
2. For EACH project, produce a dated `DESIRED_APPROVED_BASELINE` vs `AS_BUILT_AUTOPILOT` table. Identify exact Owner grants/provenance, project ID/root/branch/HEAD, dirty worktrees and active writers. Do not promote owner-reported documents into valid signatures.
3. Inventory workflow: approved requirement → task DAG → admission/eligibility classifier → native card `ready` → dispatcher claim → worker context → tool guard → code/test/review → evidence → next accepted task. For each edge mark `VERIFIED_LOCAL` only with exact code/log evidence; otherwise `REPORTED/UNKNOWN`.
4. Inventory blocked tasks with **root reason**: MISSING_SIGNED_BASELINE, MISSING_NATIVE_ADMISSION, NATIVE_APPROVAL_PROMPT, BAD_CONTEXT_INHERITANCE, REAL_SECURITY_GATE, EXTERNAL_INDEPENDENT_AUDIT, FINANCIAL_OR_DEPLOYMENT_AUTH, FAILED_TEST, PROVIDER_QUOTA, NO_NEXT_APPROVED_TASK, UNSAFE_RESOURCE_CONFLICT. Never assume every blocked task is wrongful.
5. Analyze native approval mode and scheduled/unattended-context behavior via safe metadata and redacted logs; report count of prompts for approved routine work versus true high-impact actions. No approvals.mode/off, YOLO, wildcard allowlists, config edits, cron modifications or restarts.
6. Check native Hermes Kanban/cron capabilities relevant to automatic continuation, using safe read-only calls where supported. Trace actual worker start and next-task promotion. Investigate duplicate schedulers, stale worker/locks, cross-project writers. Do not inspect credential contents.
7. For SDB, test the *documented* hypothesis of `eligible_GREEN=0`, missing signed baseline, admission not production-wired and missing supervisor **by inspection only**. For Sales, test whether K-1/K-2 blocks only release while independent approved engineering runs; do not generate fake gate files. For Villa, classify finance, privacy and production state separately.
8. Produce a single consolidated `OWNER_DECISION_PACK_GA44` with items that **actually** require approval. Deduplicate, distinguish a one-time setup grant from repeated routine actions. Explain precisely what work Hermes would continue after it receives a valid grant; propose best current native-integration strategy that avoids any duplicate dispatcher.

## Required output: one file/report per project, plus portfolio summary

- `REPORT-GA44-0`: current version, timestamp, refs, commands run, exact outputs summarized, no secrets; read-only status confirmed.
- `AUTONOMY_FRICTION_MATRIX`: project, task/approval case, approved baseline, guard classification, native trigger, observed wait duration, root-cause hypothesis, alternative, evidence, correction, approval type, owner.
- `ACTIVE_TASK_MAP`: approved/eligible/ready/running/blocked/done by project and precise reason; historical IDs preserved. Metrics show denominators; no fabricated %.
- `COEXISTENCE_RESOURCE_MAP`: current cron/gateway/queue/worker/repo writer and shared host dependencies.
- `OWNER_DECISION_PACK_GA44`: smallest set of high-impact decisions; fully disclosed scope and impact, not blanket approval.
- `PHASE_GA44_1_2_RECOMMENDATION`: bounded native integration to make real GREEN tasks flow, prerequisites, safe test plan, expected impact, rollback, and explicit non-goals.

## Exit criteria

- 100% of sampled repeated approval prompts classified `TRUE_BOUNDARY/UNNECESSARY_ROUTINE/PLATFORM_BUG/UNKNOWN` with supporting evidence or explicit UNKNOWN.
- Identify whether approved unfinished GREEN tasks actually exist in each project; distinguish legitimate `0 GREEN` from admission malfunction.
- No code changed, no cron/host mutation, no new process, no credentials opened, no task status promoted, no fabricated approval, no cost/latency improvement claimed.
- If READ-ONLY inspection itself is blocked by actual policy, stop that specific probe and report what was denied; continue other safe probes.

**Important:** User already expressed a preference for non-security engineering continuity. Do not repeatedly ask the Owner to approve routine subtasks that are verifiably within an effective project mandate. Equally, do not claim that preference alone is a signed Owner baseline if the current project runtime requires an attributable grant.
