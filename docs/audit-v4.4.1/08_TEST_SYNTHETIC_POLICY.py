"""Synthetic-only tests: verifies reference decision logic, NOT live Hermes authorization."""
import unittest
from copy import deepcopy
from importlib.machinery import SourceFileLoader
from pathlib import Path

m = SourceFileLoader("synthetic_policy", str(Path(__file__).parent / "07_SYNTHETIC_POLICY_REFERENCE.py")).load_module()


class ModelPolicyTests(unittest.TestCase):
    def setUp(self):
        self.grant = dict(status="APPROVED", expires_at="2026-12-20T00:00:00+07:00", revoked=False,
            project_id="PRJ-FAKE", repo_id="REPO-FAKE", branch="test", base_revision="abc123",
            grant_digest="sha256:fake", allowed_actions=["edit_scoped_code", "run_local_tests"],
            allowed_exact_paths=["src/example.py"])
        self.req = dict(action="edit_scoped_code", path="src/example.py", project_id="PRJ-FAKE", repo_id="REPO-FAKE",
            branch="test", base_revision="abc123", grant_digest="sha256:fake", idempotency_key="PRJ-FAKE:T1:V1",
            external_egress=False, external_cost_usd=0)
        self.ctx = dict(trusted_owner_evidence=True, expired=False, native_allows=True,
            classified_data="INTERNAL", provider_egress=False, effect_state="NONE",
            path_validated_at_effect=True, sandbox_enforced=True, exclusive_writer=True,
            sink_fencing_enforced=True, epoch=9, active_epoch=9)
    def decision(self):
        return m.decide(self.grant, self.req, self.ctx)
    def check_denied(self, reason, alter):
        alter()
        d=self.decision(); self.assertFalse(d.allowed);self.assertEqual(d.reason,reason)
    def test_valid_fixture_allows_only_approved_local_mutation(self):
        self.assertTrue(self.decision().allowed)
    def test_untrusted_owner_refuses(self): self.check_denied("MISSING_TRUSTED_GRANT",lambda:self.ctx.update(trusted_owner_evidence=False))
    def test_proposed_grant_refuses(self): self.check_denied("MISSING_TRUSTED_GRANT",lambda:self.grant.update(status="PROPOSED"))
    def test_expired_refuses(self): self.check_denied("REVOKED_OR_EXPIRED",lambda:self.ctx.update(expired=True))
    def test_revoked_refuses(self): self.check_denied("REVOKED_OR_EXPIRED",lambda:self.grant.update(revoked=True))
    def test_missing_expiry_refuses(self): self.check_denied("REVOKED_OR_EXPIRED",lambda:self.grant.update(expires_at=None))
    def test_wrong_project_refuses(self): self.check_denied("IDENTITY_MISMATCH_PROJECT_ID",lambda:self.req.update(project_id="PRJ-OTHER"))
    def test_wrong_repo_refuses(self): self.check_denied("IDENTITY_MISMATCH_REPO_ID",lambda:self.req.update(repo_id="REPO-OTHER"))
    def test_wrong_branch_refuses(self): self.check_denied("IDENTITY_MISMATCH_BRANCH",lambda:self.req.update(branch="main"))
    def test_wrong_revision_refuses(self): self.check_denied("IDENTITY_MISMATCH_BASE_REVISION",lambda:self.req.update(base_revision="def456"))
    def test_wrong_grant_digest_refuses(self): self.check_denied("IDENTITY_MISMATCH_GRANT_DIGEST",lambda:self.req.update(grant_digest="evil"))
    def test_path_outside_refuses(self): self.check_denied("PATH_NOT_GRANTED",lambda:self.req.update(path="secrets/.env"))
    def test_native_denial_preserved(self): self.check_denied("NATIVE_GUARD_DENIED",lambda:self.ctx.update(native_allows=False))
    def test_recheck_path_required(self): self.check_denied("PATH_NOT_VERIFIED_AT_EFFECT",lambda:self.ctx.update(path_validated_at_effect=False))
    def test_sandbox_required(self): self.check_denied("OS_BOUNDARY_NOT_VERIFIED",lambda:self.ctx.update(sandbox_enforced=False))
    def test_single_writer_required(self): self.check_denied("WRITER_CONFLICT",lambda:self.ctx.update(exclusive_writer=False))
    def test_fencing_required(self): self.check_denied("FENCING_NOT_VERIFIED",lambda:self.ctx.update(sink_fencing_enforced=False))
    def test_stale_epoch_denied(self): self.check_denied("STALE_EPOCH",lambda:self.ctx.update(epoch=8))
    def test_unknown_effect_denied(self): self.check_denied("RECONCILE_REQUIRED",lambda:self.ctx.update(effect_state="UNKNOWN"))
    def test_partial_effect_denied(self): self.check_denied("RECONCILE_REQUIRED",lambda:self.ctx.update(effect_state="PARTIAL"))
    def test_secret_data_denied(self): self.check_denied("DATA_CLASS_DENIED",lambda:self.ctx.update(classified_data="SECRET"))
    def test_restricted_data_denied(self): self.check_denied("DATA_CLASS_DENIED",lambda:self.ctx.update(classified_data="RESTRICTED"))
    def test_egress_denied(self): self.check_denied("EXTERNAL_EGRESS_NOT_GRANTED",lambda:self.req.update(external_egress=True))
    def test_external_spend_denied(self): self.check_denied("EXTERNAL_SPEND_NOT_GRANTED",lambda:self.req.update(external_cost_usd=0.01))
    def test_missing_key_denied(self): self.check_denied("MISSING_TASK_KEY",lambda:self.req.update(idempotency_key=None))
    def test_blank_key_denied(self): self.check_denied("MISSING_TASK_KEY",lambda:self.req.update(idempotency_key=" "))
    def test_missing_data_class_denied(self): self.check_denied("DATA_CLASS_DENIED",lambda:self.ctx.pop("classified_data"))
    def test_missing_effect_state_denied(self): self.check_denied("RECONCILE_REQUIRED",lambda:self.ctx.pop("effect_state"))
    def test_nan_spend_denied(self): self.check_denied("EXTERNAL_SPEND_NOT_GRANTED",lambda:self.req.update(external_cost_usd="NaN"))
    def test_infinite_spend_denied(self): self.check_denied("EXTERNAL_SPEND_NOT_GRANTED",lambda:self.req.update(external_cost_usd="Infinity"))
    def test_missing_spend_amount_denied(self): self.check_denied("EXTERNAL_SPEND_NOT_GRANTED",lambda:self.req.pop("external_cost_usd"))
    def test_not_granted_action_denied(self): self.check_denied("ACTION_NOT_GRANTED",lambda:self.req.update(action="write_scoped_documentation"))
    def test_unknown_action_denied(self): self.check_denied("UNKNOWN_ACTION",lambda:self.req.update(action="access_anything"))
    def test_critical_actions_denied(self):
        for a in m.CRITICAL:
            with self.subTest(a=a):
                self.req['action']=a
                self.assertEqual(self.decision().reason,"HUMAN_CRITICAL")
    def test_replay_same_payload_safe(self):
        state={};key=("PRJ-FAKE","TASK-1")
        self.assertEqual(m.admit_once(state,key,"sha256:x"),"ADMITTED")
        self.assertEqual(m.admit_once(state,key,"sha256:x"),"ALREADY_ADMITTED")
        self.assertEqual(len(state),1)
    def test_same_task_changed_payload_rejected(self):
        state={};key=("PRJ-FAKE","TASK-1")
        m.admit_once(state,key,"sha256:x")
        self.assertEqual(m.admit_once(state,key,"sha256:y"),"PAYLOAD_CONFLICT")
        self.assertEqual(state[key],"sha256:x")
    def test_local_test_nonmutating_allowed_only_with_key(self):
        self.req.update(action="run_local_tests",path="")
        self.assertTrue(self.decision().allowed)
    def test_no_grant_when_native_allows_still_denied(self):
        self.grant['status']="PROPOSED"
        self.assertFalse(self.decision().allowed)
    def test_critical_overrides_allowed_list(self):
        self.req['action']='deploy'
        self.grant['allowed_actions'].append('deploy')
        self.assertEqual(self.decision().reason,'HUMAN_CRITICAL')

if __name__ == '__main__': unittest.main(verbosity=2)
