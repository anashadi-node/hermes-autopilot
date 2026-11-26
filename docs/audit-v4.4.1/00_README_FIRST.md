# Hermes Global Autopilot V4.4.1 — Double Audit & Safe Handoff

**Read first. Status: `SPEC_REVISION_ONLY / PASS_DOCUMENT + PASS_SYNTHETIC_MODEL / NOT_RUNTIME_VERIFIED`.**

This package is a **revised audited proposal**, not a ready-to-install Hermes plugin, not a permission token and not a live autopilot. It does not change existing Sales, SDB, Villa, cron, gateway or security configuration. Never use any generated template as an Owner signature. Its purpose is to eliminate avoidable engineering approval prompts without bypassing security, privacy or native authorizations.

## Files

- `01_INDEPENDENT_DOUBLE_AUDIT_REPORT.md`: actual original V4.4 findings and source limitations.
- `02_ENTERPRISE_AUTONOMY_SPEC_V4_4_1.md`: fixed, traceable security-first architecture with proposed requirements.
- `03_DELEGATION_PROPOSAL_TEMPLATE.json` and `04_DELEGATION_PROPOSAL_SCHEMA.json`: **non-executable** structured decision proposal. The schema actively forbids `APPROVED`.
- `05_ACCEPTANCE_MATRIX_V441.csv`: 42 detailed intended tests; every test status `NOT_RUN` for Hermes runtime.
- `06_HERMES_GA441_0_READ_ONLY_AUDIT_PROMPT.md`: **the only file suitable to give Hermes now**, with Project Knowledge context and Owner permission for safe read-only metadata inspection. If native Hermes approval refuses, do not bypass it.
- `07_SYNTHETIC_POLICY_REFERENCE.py`: isolated reference model; no production integration or cryptographic validation.
- `08_TEST_SYNTHETIC_POLICY.py`: 39 local unit tests for the reference model.
- `09_SYNTHETIC_TEST_LOG.txt`: exact executed synthetic test transcript.
- `10_MECHANICAL_AUDITOR.py`: repeatable document/JSON schema/reference checks, requires `jsonschema` package; **does not touch Hermes runtime**.
- `11_AUDIT_EXECUTION_RESULTS.json`: actual local audit outputs and source sha.
- `14_SOURCE_V4_4_ORIGINAL.zip`: exact original V4.4 source for reproducible offline audit.
- `12_CONTROLLED_CANARY_AND_ROLLBACK.md`: future phased implementation and test gates.
- `13_CHANGELOG.md`: specific corrections from V4.4.

## Minimal recommended sequence

1. **Now:** use only `06_HERMES_GA441_0_READ_ONLY_AUDIT_PROMPT.md` with knowledge of existing approved project limitations. Hermes returns sanitized report and one consolidated decision pack.
2. **After review:** Owner approves specific changes per project, including trusted authorization isolation, OS sandbox, tool restrictions, network/LLM egress, and native admission adapter. An actual signature or accountable UI approval must be established outside the worker's self-claim.
3. **Isolated synthetic runtime canary:** run through the *actual installed Hermes native* dispatcher, not another dispatcher; execute authorized noncritical tasks and deliberately inject faults within a disposable environment.
4. **Safety gates:** fail closed on privilege escalation, unsafe effect/retry, untrusted grant, cross-project write, secret access, K-1/K-2 bypass, test downgrade or unknown release status.
5. **Measured evaluation:** compare the number of routine approvals, accepted slices, regressions and tokens against dated baseline. Only then select one active project for controlled activation.

## Nonnegotiable boundaries

Security > privacy > authorization > verified quality > autonomy > token efficiency. No one can guarantee 100% future bug-free operation. A documented security requirement or passing unit test is not proof of enforceable boundary on the user's PC. Do not call the package `fully operational`, `enterprise certified` or `9.9/10 runtime` before audited real-world evidence.
