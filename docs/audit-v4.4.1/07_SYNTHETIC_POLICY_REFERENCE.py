"""GA441 synthetic POLICY MODEL ONLY. NOT a Hermes plugin, sandbox, guard or authorization verifier.

No shell, file writes, network, secrets, signing or live-state changes.
`trusted_owner_evidence` is injected as a TEST FIXTURE; a live design needs an
independent verifier that a worker cannot impersonate.
"""
from dataclasses import dataclass
from typing import Mapping, Any
from decimal import Decimal, InvalidOperation

ALLOWED = frozenset({
    "read_project_metadata", "read_permitted_project_files", "edit_scoped_code",
    "run_local_tests", "write_scoped_documentation", "signed_local_commit"
})
CRITICAL = frozenset({
    "read_secret", "read_credentials", "security_policy_change", "change_acl",
    "deploy", "push", "merge", "delete_data", "destructive_migration", "bank_change",
    "move_money", "real_outreach", "provider_egress", "host_service_change",
    "install_plugin", "modify_owner_grant", "disable_approval_guard"
})
MUTATING = frozenset({"edit_scoped_code", "write_scoped_documentation", "signed_local_commit"})


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


def decide(grant: Mapping[str, Any], req: Mapping[str, Any], ctx: Mapping[str, Any]) -> Decision:
    """Fail-closed model of ordering; all trust and sandbox facts are mocked inputs."""
    action = req.get("action")
    if action in CRITICAL:
        return Decision(False, "HUMAN_CRITICAL")
    if action not in ALLOWED:
        return Decision(False, "UNKNOWN_ACTION")
    if grant.get("status") != "APPROVED" or not ctx.get("trusted_owner_evidence", False):
        return Decision(False, "MISSING_TRUSTED_GRANT")
    if grant.get("revoked") or not grant.get("expires_at") or ctx.get("expired", True):
        return Decision(False, "REVOKED_OR_EXPIRED")
    for field in ("project_id", "repo_id", "branch", "base_revision", "grant_digest"):
        if not grant.get(field) or req.get(field) != grant[field]:
            return Decision(False, f"IDENTITY_MISMATCH_{field.upper()}")
    if action not in grant.get("allowed_actions", []):
        return Decision(False, "ACTION_NOT_GRANTED")
    if ctx.get("native_allows") is not True:
        return Decision(False, "NATIVE_GUARD_DENIED")
    if ctx.get("classified_data") not in {"PUBLIC", "INTERNAL"}:
        return Decision(False, "DATA_CLASS_DENIED")
    if req.get("external_egress") or ctx.get("provider_egress"):
        return Decision(False, "EXTERNAL_EGRESS_NOT_GRANTED")
    try:
        charge = Decimal(str(req["external_cost_usd"]))
        if not charge.is_finite() or charge < 0 or charge != 0:
            return Decision(False, "EXTERNAL_SPEND_NOT_GRANTED")
    except (KeyError, InvalidOperation, ValueError, TypeError):
        return Decision(False, "EXTERNAL_SPEND_NOT_GRANTED")
    if ctx.get("effect_state") not in {"NONE", "CONFIRMED_NOOP"}:
        return Decision(False, "RECONCILE_REQUIRED")
    if action in MUTATING:
        if req.get("path") not in grant.get("allowed_exact_paths", []):
            return Decision(False, "PATH_NOT_GRANTED")
        if ctx.get("path_validated_at_effect") is not True:
            return Decision(False, "PATH_NOT_VERIFIED_AT_EFFECT")
        if ctx.get("sandbox_enforced") is not True:
            return Decision(False, "OS_BOUNDARY_NOT_VERIFIED")
        if ctx.get("exclusive_writer") is not True:
            return Decision(False, "WRITER_CONFLICT")
        if ctx.get("sink_fencing_enforced") is not True:
            return Decision(False, "FENCING_NOT_VERIFIED")
        if ctx.get("epoch") != ctx.get("active_epoch"):
            return Decision(False, "STALE_EPOCH")
    if not isinstance(req.get("idempotency_key"), str) or not req.get("idempotency_key").strip():
        return Decision(False, "MISSING_TASK_KEY")
    return Decision(True, "ALLOW_BOUNDED_ENGINEERING")


def admit_once(registry: dict, key: tuple, payload_digest: str) -> str:
    """In-memory logical task admission only; NOT an effect-sink guarantee."""
    old = registry.get(key)
    if old is not None:
        return "ALREADY_ADMITTED" if old == payload_digest else "PAYLOAD_CONFLICT"
    registry[key] = payload_digest
    return "ADMITTED"
