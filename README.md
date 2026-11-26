# Hermes Autopilot — GA44 / V4.4.1

**Status: `PROPOSED` — not installed, not activated, nothing here runs by itself.**
This repository publishes an *audited design package* for safety-first continuous autonomy on top of
[Hermes Agent](https://hermes-agent.nousresearch.com/docs). It is documentation plus reference code for
policy simulation and mechanical auditing. It is **not** a patch, installer, or runtime component of Hermes.

## What the proposal covers

- **Bounded delegation** — autonomy only inside an explicit, verifiable, per-project grant.
- **Per-effect authorization** — approval is bound to the concrete effect (path, command, target), not to a vague plan.
- **Idempotent receipts** — a committed change is provable, and a lost acknowledgement cannot cause a second effect.
- **No self-approval** — a worker cannot sign, verify, or widen its own authority.
- **Evidence over assertion** — a task is done only with machine-checkable evidence; otherwise it stays `UNKNOWN`.
- **Canary + rollback** — phases with measurable exit criteria and a tested way back.

## What this repository is not

- Not an autonomy toggle, and not a way to bypass Hermes native approvals.
- Not a sandbox: approval checks are a tool-level control, not OS isolation.
- Contains no credentials, no customer data, and no project source code.
- Not "enterprise certified" — see *Known limits* below.

## Contents

| Path | What it is |
|---|---|
| `docs/audit-v4.4.1/00_README_FIRST.md` | How to read and execute the audit package |
| `docs/audit-v4.4.1/01_INDEPENDENT_DOUBLE_AUDIT_REPORT.md` | Independent double audit: 18 findings (AUD-01…18), all `NOT_RUN` |
| `docs/audit-v4.4.1/02_ENTERPRISE_AUTONOMY_SPEC_V4_4_1.md` | The specification: principles, grants, gates, per-project overlays |
| `docs/audit-v4.4.1/03–04` | Delegation proposal template and JSON schema (`status` is const `PROPOSED`; `additionalProperties: false`) |
| `docs/audit-v4.4.1/05_ACCEPTANCE_MATRIX_V441.csv` | 42 acceptance scenarios (20 requirement IDs), all `NOT_RUN` |
| `docs/audit-v4.4.1/06_HERMES_GA441_0_READ_ONLY_AUDIT_PROMPT.md` | The read-only forensic audit brief used to produce GA441-0 |
| `docs/audit-v4.4.1/07–09` | Reference policy engine, 39 synthetic tests, and their execution log |
| `docs/audit-v4.4.1/10_MECHANICAL_AUDITOR.py` | Stdlib-only mechanical auditor (manifest + matrix checks) |
| `docs/audit-v4.4.1/11_AUDIT_EXECUTION_RESULTS.json` | Audit results: 9 negative schema mutations rejected; runtime `NOT_RUN`; activation `BLOCKED` |
| `docs/audit-v4.4.1/12_CONTROLLED_CANARY_AND_ROLLBACK.md` | Canary and rollback procedure |
| `docs/audit-v4.4.1/15_SHA256SUMS.txt` | Manifest of the original package (16 entries) |
| `docs/v4.4-source/` | The V4.4 source documents that V4.4.1 builds on |

## Verify what you downloaded

```bash
# 15 of 16 manifest entries verify against the published files.
# Entry 14 is the nested source archive, published expanded under docs/v4.4-source/,
# with its own hash in docs/v4.4-source/SOURCE_ARCHIVE_SHA256.txt
cd docs/audit-v4.4.1
sha256sum -c 15_SHA256SUMS.txt 2>&1 | grep -v '14_SOURCE_V4_4_ORIGINAL.zip'

# the package this repository was extracted from
sha256sum HERMES_GLOBAL_AUTOPILOT_V4_4_1_DOUBLE_AUDITED.zip
# 990286253a4a10514ddabe6a3f6deca0369220aae1b5ff6844cabeb36118cfd9
```

Integrity (hash) is not provenance: the package is **unsigned** and no publisher identity is bound to it.

## Known limits (measured, not assumed)

- **42/42 acceptance scenarios were not executed.** Nothing in this package has been proven against a live runtime.
- **18 audit findings remain open**, two of them blockers for activation (grant provenance; approval is not a sandbox).
- **Approval is not isolation.** On a single-user host, workers, gateway, and repositories share one UID; tool-level approval does not confine a process.
- **Enforcement effectiveness is `NOT_MEASURED`.**
- The reference policy engine and tests are for simulation; they are not wired into Hermes.

## Roadmap (proposed, not executed)

| Phase | Goal | Exit criterion |
|---|---|---|
| GA441-1 | Trust and grant design | Reviewed design; zero runtime change |
| GA441-2 | Synthetic canary in an isolated enclave | 42/42 scenarios observed with evidence |
| GA441-3 | Single-project pilot | One real task closed with a receipt and passing tests |
| GA441-4 | Federated multi-project | Two projects in parallel, no resource collisions |
| GA441-5 | Before/after friction measurement | Read-only approval prompts down ≥50%, safety gates unchanged |

## License

No license is granted yet. Until the owner adds one, all rights are reserved.
