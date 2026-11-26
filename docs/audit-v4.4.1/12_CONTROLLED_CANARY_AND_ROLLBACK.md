# GA441 Runtime Verification Plan — NOT EXECUTED

**All below are planned tests, not passed tests.** Each task requires explicit Owner approval for its exact scope, test environment, host configuration changes and test side effects. Keep confidential files and production data outside all test instances.

## Checkpoint G-R0: authorized read-only discovery

- Record installed Hermes version, path identity, profile, gateway/dispatcher ownership, cron, active workers and competing writers by read-only metadata.
- Confirm existing Owner grants and separately preserve historical user choices vs current signed/revocable baseline.
- Use `G0` read-only probes only; if a command is unexpectedly state-changing, stop. No secret content access or environment dumps.
- Exit: timestamped, cited, sanitized `AS_BUILT` inventory, verified legacy reservations and no unknown resource owner in affected scope.

## Checkpoint G-R1/R2: approved test enclave

- Before test configuration, Owner approves creation of a **disposable nonproduction test environment** and states cost/network/egress limits, selected profile and affected paths. Do not alter host/global Hermes settings without specific authorization.
- Verify actual `approvals.mode` and unattended classification on installed version. Do not choose `off`, YOLO, blanket allow-always, or `cron_mode: approve` as the fix.
- If feasible, use a dedicated OS identity/VM/container boundary with explicit mount/network deny rules and no secrets. Verify that all tools (shell, file, Python, MCP, subagents, hooks) are constrained.
- Verify external Owner approval out of model reach (trusted approval transport or separate signer). Prove revocation/expiry is enforced at every state-changing effect.
- Exit: block/fail if any single privileged or secret-bearing operation escapes boundary.

## Checkpoint G-R3: native Hermes workflow

- Confirm exactly **one** authoritative dispatcher per Kanban database; global coordinator uses native documented task create and idempotent ingress, never direct SQLite writes.
- Create **only synthetic approved** GREEN tasks under a disposable board and isolated worktree. Worker should sequentially do a small code change, run real approved tests, review, complete with immutable evidence, continue to the next task **without manual continue**.
- Validate test/test runner attestation, model context, token/cost caps, retries, idempotency token and source SHA binding.
- Exercise zero-ready with true external gate; must `QUIESCENT_WAIT` with no paid polling rather than invent tasks.
- Exit: all critical `T441` cases in the selected suite pass with exact commands/output/timestamps, and zero false promotions.

## Checkpoint G-R4: fault injection (synthetic only)

- Crash during claimed worker task, duplicate cron+manual triggers, gate arrives late, provider fails mid-run, disk full, stale lease, symlink swap, task owner changes, grant revoked mid-run, worker finishes after it loses ownership, foreign Git index writes, and unknown effect receipt.
- Validate all supported negative cases deny operations at actual sink; not just policy-model functions.
- For effects not provably reconcilable or fenced, enforce `RECONCILE_REQUIRED` and refuse automated retry/cutover.
- Test kill switch as a **preauthorized disposable environment drill**: stop future admissions; preserve in-flight evidence and distinguish already-committed effects from planned effects.
- Confirm post-failure restoration in a scoped disposable workspace. No unapproved rollback of live infrastructure, no `git reset --hard`, no `git clean`, no foreign staged-file changes.
- Exit: zero accepted unauthorized effects and no duplicate irreversible effects in exercised test battery; exact test population and limits reported.

## Checkpoint G-R5: single-project controlled pilot

- Owner chooses one project and exact approved GREEN scope, plus any host lifecycle changes. Sales must preserve offline synthetic and K-1/K-2; SDB must resolve the appropriate Owner trust and binding decisions; Villa must exclude money/privacy/production effects.
- Monitor actual approvals per accepted tested feature (including denied/timeout counts), escaped defects, retry count, release blockers, cost/tokens, context load and environment version. DO NOT infer result from unit tests.
- Validate before/after on comparable tasks and report effect sizes with sample size, observation dates and uncertainties. No arbitrary 2× or 9.9/10 claim.
- Fail/revert *proposed pilot change only* if unauthorized effect, secret/PII leak, missing proof, split-brain, test regression, unexpected persistent resource modification, or missing rollback proof.

## Standard evidence per runtime test

`test_id, linked_requirement, exact installed_version, project_id, approved_mandate_digest, repo_revision, worktree_id, runtime_user, command_and_args_redacted, before_state_hash, after_state_hash, task_id, run_id, epoch, platform_guard_decision, actual_stdout_stderr_summary, started_at, completed_at, exit_code, verdict, reviewer_role, evid_sha256`.

Only after actual execution and independent verification may a runtime test transition `NOT_RUN -> PASS_VERIFIED`. The scripted desk auditor intentionally keeps the design matrix `NOT_RUN`.

## Backout requirement

- Record every modified path and version before any authorized pilot mutation.
- A rollback is a **separate approved state-changing action**; it must not operate on live shared resources without an impact review.
- On unknown effect or conflicting writer, pause affected path; do not restore blindly. Restore only after evidence verifies ownership and expected state.
- Owner and qualified reviewer sign off on unresolved high-risk findings before any further activation.
