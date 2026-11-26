# V4.4 -> V4.4.1 audit-driven specification change

**Version scope:** backward-compatible *design proposal*, not an upgrade of installed Hermes. No project baseline or approved IDs automatically changed.

- Added 20 canonical draft requirement IDs and linked 42 test-case descriptions, replacing V4.4's orphaned references and 24 insufficiently linked tests.
- Added separate proposed grant JSON+strict proposal schema. Status `APPROVED` is rejected at schema level, preventing mistaken use as permission evidence.
- Made expiry and external spend boundaries explicit; proposed external spend/egress defaults to zero, parallel writes to one per protected resource.
- Specified actor separation for Owner signing, grants, revocation, per-effect revalidation, path/root/branch binding and OS/tool enforcement.
- Distinguished native command-level smart approval from accountable Owner authorization and real security confinement.
- Added hard preflight precedence for high-risk actions, unknown results and security policy modifications; no blanket approval, no bypass.
- Specified idempotency at two layers, persistent effect receipts and prohibition on blind retry of unknown external effects.
- Retained V4.3 safe coexistence but made engineering continuity through existing Hermes native ingress the positive goal.
- Added verification for PII, provider egress, supply-chain skills/plugins, prompts from untrusted artifacts, and same-UID signer access.
- Added structured GA441 read-only forensic prompt and future runtime canary/rollback protocol.
- Added standalone testable synthetic reference-policy model (not production guard) and executable mechanical audit.
- Source V4.2 remains unavailable; interoperability and actual model/host support remain `NOT_RUN`.
