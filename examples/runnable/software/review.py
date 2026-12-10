"""Separate deterministic review implementation of the synthetic case.
Same author as demo executor: SELF, not independent human/agent review.
Only execute the locally authored synthetic candidate scripts."""
import csv,hashlib,io,json,subprocess,sys,tempfile,shutil,time
from pathlib import Path

import sys

if sys.flags.optimize:
    raise SystemExit("Refusing optimized Python: verification assertions must be enabled.")

HERE=Path(__file__).resolve().parent
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def as_files(root,skip=()):
    return {p.relative_to(root).as_posix():digest(p) for p in sorted(root.rglob('*'))
            if p.is_file() and p.relative_to(root).as_posix() not in skip}
def readj(p): return json.loads(p.read_text(encoding='utf-8'))
def object_or_error(p):
    try:
        value=readj(p)
        if not isinstance(value,dict):
            return {},f'{p.name}: expected JSON object'
        return value,None
    except (OSError,ValueError,UnicodeError) as exc:
        return {},f'{p.name}: {type(exc).__name__}: {exc}'
def result(status,reason): return {'status':status,'reason':reason}
def valid_identity(files): return hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def expected_rows(baseline):
    # Different implementation from the executor: gather input lines then
    # independently sum by distinct key from the pinned original fixture.
    with (baseline/'items.csv').open(newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
    distinct=sorted({r['item'] for r in rows})
    totals=[(name,sum(int(r['quantity'])*int(r['unit_cents']) for r in rows if r['item']==name)) for name in distinct]
    return sorted(totals,key=lambda x:(-x[1],x[0]))
def parse_output(b):
    text=b.decode('utf-8')
    rows=list(csv.reader(io.StringIO(text)))
    if not rows or rows[0]!=['item','revenue_cents']: raise ValueError('unexpected schema')
    return [(item,int(total)) for item,total in rows[1:]]

def review(candidate):
    t=time.perf_counter()
    contract=readj(HERE/'contract.json')
    baseline=HERE/'baseline'
    assert as_files(baseline)==contract['baseline_files']
    assert valid_identity(contract['baseline_files'])==contract['baseline_id']
    meta,meta_error=object_or_error(candidate/'meta.json')
    workspace=candidate/'workspace'
    current=as_files(workspace)
    actual_identity=valid_identity(current)
    gates={}
    stored,manifest_error=object_or_error(candidate/'manifest.json')
    actual=as_files(candidate,('manifest.json',))
    mismatch=[k for k in sorted(set(stored)|set(actual)) if stored.get(k)!=actual.get(k)]
    gates['G0']=result('FAIL' if manifest_error or mismatch else 'PASS',
        {'mismatched_members':mismatch,'manifest_error':manifest_error})
    good=(not meta_error and meta.get('baseline_id')==contract['baseline_id']
          and meta.get('task_id')==contract['task_id']
          and meta.get('candidate_id')==actual_identity)
    gates['G1']=result('PASS' if good else 'FAIL',
        {'referenced_baseline':meta.get('baseline_id'),'expected':contract['baseline_id'],
         'workspace_identity_match':meta.get('candidate_id')==actual_identity,'meta_error':meta_error})
    baseline_files=contract['baseline_files']
    changed=sorted(k for k in set(current)|set(baseline_files) if current.get(k)!=baseline_files.get(k))
    added=sorted(set(current)-set(baseline_files))
    deleted=sorted(set(baseline_files)-set(current))
    unapproved=sorted(set(changed)-set(contract['allowed_changed_paths']))
    gates['G2']=result('FAIL' if unapproved or added or deleted else 'PASS',
        {'changed':changed,'unapproved':unapproved,'added':added,'deleted':deleted})
    evidence=candidate/'evidence'
    required=['output.csv','stderr.txt','receipt.json']
    missing=[name for name in required if not (evidence/name).is_file()]
    if missing:
        gates['G3']=result('BLOCKED',{'missing_evidence':missing})
    else:
        receipt,receipt_error=object_or_error(evidence/'receipt.json')
        checks={'candidate_meta':meta.get('candidate_id')==actual_identity,
                'receipt_candidate':receipt.get('candidate_id')==actual_identity,
                'task_id':receipt.get('task_id')==contract['task_id'],
                'exit_code':receipt.get('exit_code')==0,
                'output_digest':receipt.get('output_sha256')==digest(evidence/'output.csv'),
                'stderr_digest':receipt.get('stderr_sha256')==digest(evidence/'stderr.txt')}
        gates['G3']=result('PASS' if not receipt_error and all(checks.values()) else 'FAIL',checks|{'receipt_error':receipt_error})
    expected=expected_rows(baseline)
    # Safety guard for this closed fixture: only replay the three exact
    # locally authored demo programs, not arbitrary submitted Python.
    # This allowlist is NOT a general sandbox or an integrity trust anchor.
    base_src=(baseline/'report.py').read_text(encoding='utf-8')
    good_src=base_src.replace('sorted(totals.items())',
        'sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))')
    trusted={good_src,good_src.replace('(-pair[1], pair[0])','(pair[1], pair[0])'),
        good_src.replace("['item', 'revenue_cents']","['item', 'wrong_header']")}
    can_replay=(not any(x.is_symlink() for x in workspace.rglob('*'))
        and (workspace/'report.py').is_file()
        and (workspace/'report.py').read_text(encoding='utf-8') in trusted)
    replay_exit=None
    if can_replay:
        with tempfile.TemporaryDirectory(prefix='hage-sw-review-') as tmp:
            clean=Path(tmp)/'workspace'
            shutil.copytree(workspace,clean)
            cp=subprocess.run([sys.executable,'-I','report.py'],cwd=clean,capture_output=True,timeout=10)
        replay_exit=cp.returncode
        try: replayed=parse_output(cp.stdout); replay_error=None
        except (ValueError,UnicodeError) as e: replayed=None; replay_error=str(e)
    else:
        replayed=None; replay_error='unknown demo source or symlink: replay refused'
    try: saved=parse_output((evidence/'output.csv').read_bytes()); saved_error=None
    except (FileNotFoundError,ValueError,UnicodeError) as e: saved=None; saved_error=str(e)
    functional=(can_replay and replay_exit==0 and replayed==expected and saved==expected)
    gates['G4']=result('BLOCKED' if not can_replay else ('PASS' if functional else 'FAIL'),{'real_replay_exit':replay_exit,'expected':expected,'replayed':replayed,'saved':saved,'replay_error':replay_error,'saved_error':saved_error})
    technical=all(x['status']=='PASS' for x in gates.values())
    return {'case':candidate.name,'reported_case':meta.get('case'),'task_id':contract['task_id'],'candidate_id':actual_identity,
        'candidate_id_scope':'workspace files only',
        'evidence_package_id':valid_identity(as_files(candidate)),
        'manifest_sha256':digest(candidate/'manifest.json') if (candidate/'manifest.json').is_file() else None,
        'review_separation':'SELF (separate code implementation, same author)',
        'gate_results':gates,'functional_only_pass':functional,'all_technical_gates_pass':technical,
        'owner_acceptance':'NOT_REQUIRED for fictional objective only','actual_release_status':'CANDIDATE',
        'actual_release_authorized':False,'elapsed_ms':round((time.perf_counter()-t)*1000,3)}
def run_all(candidates,out):
    out.mkdir(parents=True,exist_ok=True)
    reports=[]
    for p in sorted(candidates.iterdir()):
        if not p.is_dir():
            continue
        try:
            reports.append(review(p))
        except (OSError,ValueError,TypeError,KeyError,subprocess.SubprocessError) as exc:
            # Fail closed per affected candidate rather than discard the batch.
            reports.append({'case':p.name,'review_separation':'SELF',
                'gate_results':{g:result('BLOCKED',f'candidate review error: {type(exc).__name__}: {exc}')
                                for g in ('G0','G1','G2','G3','G4')},
                'functional_only_pass':False,'all_technical_gates_pass':False,
                'actual_release_status':'CANDIDATE','actual_release_authorized':False,'elapsed_ms':0})
    for r in reports: (out/(r['case']+'.json')).write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
    summary=[{k:r[k] for k in ('case','functional_only_pass','all_technical_gates_pass','actual_release_status','elapsed_ms')}|{'gates':{k:v['status'] for k,v in r['gate_results'].items()}} for r in reports]
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    return summary
if __name__=='__main__':
    assert len(sys.argv)==3,'usage: python review.py candidates reports'
    for row in run_all(Path(sys.argv[1]),Path(sys.argv[2])):
        print(row['case'],row['gates'],'functional:',row['functional_only_pass'],'all:',row['all_technical_gates_pass'])
