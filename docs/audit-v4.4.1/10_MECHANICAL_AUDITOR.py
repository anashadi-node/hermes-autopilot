"""GA441 repeatable document/contract audit. Does not inspect or mutate Hermes runtime."""
import csv, json, hashlib, re, subprocess, sys, zipfile
from pathlib import Path
from copy import deepcopy

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'14_SOURCE_V4_4_ORIGINAL.zip'

def hash_file(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check(condition, msg):
    if not condition: raise AssertionError(msg)

def run():
    spec=(ROOT/'02_ENTERPRISE_AUTONOMY_SPEC_V4_4_1.md').read_text(encoding='utf-8')
    report=(ROOT/'01_INDEPENDENT_DOUBLE_AUDIT_REPORT.md').read_text(encoding='utf-8')
    prompt=(ROOT/'06_HERMES_GA441_0_READ_ONLY_AUDIT_PROMPT.md').read_text(encoding='utf-8')
    check(SOURCE.is_file(), 'Original V4.4 ZIP not found')
    check(zipfile.ZipFile(SOURCE).testzip() is None, 'Source zip CRC fail')
    with zipfile.ZipFile(SOURCE) as z:
        srcmd=z.read('hermes_v44/HERMES_GLOBAL_AUTOPILOT_V4_4_CONTINUOUS_AUTONOMY_ARCHITECTURE.md').decode('utf-8')
        names=z.namelist()
        check(len(names)==5,'Original ZIP unexpected member count')
        check(all(not name.startswith('/') and '..' not in Path(name).parts for name in names),'unsafe source path')
    check('max_parallel_tasks: 2' in srcmd and 'expires_at: null' in srcmd and 'cost_cap: null' in srcmd,'source issue evidence mismatch')
    defs={}
    for line in spec.splitlines():
        m=re.match(r'^\|\s*((?:OBJ|BUS|FR|SEC|NFR|DATA|API|TEST)-GA44-\d{2})\s*\|',line)
        if m:
            check(m.group(1) not in defs, 'Duplicate requirement definition '+m.group(1))
            defs[m.group(1)]=line
    check(len(defs)>=17,'Too few defined requirements')
    with (ROOT/'05_ACCEPTANCE_MATRIX_V441.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
    check(len(rows)==42,'Unexpected test count')
    ids=set(); linked=set()
    for row in rows:
        test_id=row['test_id'];req=row['requirement_id']
        check(bool(re.fullmatch(r'T441-\d{2}',test_id)), 'Malformed test id '+test_id)
        check(test_id not in ids,'Duplicate test id '+test_id);ids.add(test_id)
        check(req in defs,'Dangling requirement '+req)
        check(row['execution_status']=='NOT_RUN','Unexecuted task marked as PASS')
        check(not row['evidence_ref'],'Unexpected live evidence ref in unrun test')
        check(len(row['expected_observable'])>=16,'Expected oracle too short')
        linked.add(req)
    missing=[]
    for req,line in defs.items():
        if req not in linked and req.startswith(('FR','SEC','NFR','DATA','API','TEST')):
            missing.append(req)
        for t in re.findall(r'T441-\d{2}',line):
            check(t in ids,'Spec links missing test '+t)
    check(not missing, 'Requirements without test row '+str(missing))
    schema=json.loads((ROOT/'04_DELEGATION_PROPOSAL_SCHEMA.json').read_text())
    proposal=json.loads((ROOT/'03_DELEGATION_PROPOSAL_TEMPLATE.json').read_text())
    import jsonschema
    jsonschema.Draft202012Validator.check_schema(schema)
    v=jsonschema.Draft202012Validator(schema)
    check(not list(v.iter_errors(proposal)),'Proposal fails schema')
    mutation_cases=[]
    for name,mutate in (
       ('approve-in-template',lambda p:p.update(status='APPROVED')),
       ('wildcard-path',lambda p:p.update(allowed_exact_paths=['src/**'])),
       ('cross-directory-path',lambda p:p.update(allowed_exact_paths=['../secrets'])) ,
       ('external-egress',lambda p:p.update(external_egress_allowed=True)),
       ('enable-provider',lambda p:p.update(approved_model_providers=['internet-model'])),
       ('broad-parallel-writers',lambda p:p.update(max_parallel_writers_per_resource=2)),
       ('hidden-field',lambda p:p.update(elevated_capability=True)),
       ('missing-mandate',lambda p:p.pop('mandate_id')),
       ('unauthorized-action',lambda p:p.update(allowed_actions=['deploy'])),
    ):
        p=deepcopy(proposal);mutate(p)
        check(bool(list(v.iter_errors(p))), 'Schema accepted mutation '+name)
        mutation_cases.append(name)
    r=subprocess.run([sys.executable,str(ROOT/'08_TEST_SYNTHETIC_POLICY.py')],cwd=ROOT,capture_output=True,text=True)
    check(r.returncode==0,'Synthetic policy model tests FAIL\n'+r.stderr)
    m=re.search(r'Ran (\d+) tests',r.stderr)
    check(m is not None,'No test count')
    test_n=int(m.group(1));check(test_n>=30,'Too few synthetic tests')
    checks={
      'original_zip_crc': 'PASS',
      'original_zip_members': len(names),
      'original_document_issues_confirmed':'PASS',
      'defined_requirement_ids':len(defs),
      'acceptance_cases':len(rows),
      'test_ids_unique':'PASS',
      'all_test_requirement_refs_resolve':'PASS',
      'all_tests_not_run':'PASS',
      'proposal_schema_valid':'PASS',
      'proposal_example_valid':'PASS',
      'negative_schema_mutations_rejected':len(mutation_cases),
      'synthetic_policy_unit_tests_passed':test_n,
      'runtime_hermes':'NOT_RUN',
      'v42_exact_compatibility':'NOT_RUN',
      'human_independent_security_assurance':'NOT_RUN',
      'global_activation':'BLOCKED'
    }
    out={'audit_name':'GA441 structural + synthetic model double audit','audit_date':'2026-11-26',
      'result':'PASS_DOCUMENT_AND_SYNTHETIC_MODEL_ONLY',
      'checks':checks,'schema_mutations':mutation_cases,'original_v44_sha256':hash_file(SOURCE),
      'artifacts_sha256':{p.name:hash_file(p) for p in ROOT.iterdir() if p.is_file() and p.name not in ('11_AUDIT_EXECUTION_RESULTS.json','09_SYNTHETIC_TEST_LOG.txt','10_MECHANICAL_AUDITOR.py')},
      'limitations':['No Hermes runtime or host accessed','No actual project code changed','No cryptographic Owner-trust verified','No OS sandbox isolation verified','No independent human audit','No deploy or production operations performed']}
    (ROOT/'11_AUDIT_EXECUTION_RESULTS.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps(checks,indent=2))

if __name__=='__main__':run()
