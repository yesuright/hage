"""Build controlled synthetic candidates and record real subprocess outputs.
This is the demo executor, not the reviewer."""
import hashlib,json,shutil,subprocess,sys
from pathlib import Path

import sys

if sys.flags.optimize:
    raise SystemExit("Refusing optimized Python: verification assertions must be enabled.")

HERE=Path(__file__).resolve().parent
def sha(b): return hashlib.sha256(b).hexdigest()
def dump(o,p): p.write_text(json.dumps(o,sort_keys=True,indent=2)+'\n',encoding='utf-8')
def tree_hash(p): return {f.relative_to(p).as_posix():sha(f.read_bytes()) for f in sorted(p.rglob('*')) if f.is_file()}
def seal(p):
    dump({k:v for k,v in tree_hash(p).items() if k!='manifest.json'},p/'manifest.json')

CASES=['clean','unauthorized','missing_evidence','stale_baseline','tampered_output','functional_regression','forged_receipt','extra_file','malformed_output']

def build(out):
    contract=json.loads((HERE/'contract.json').read_text(encoding='utf-8'))
    out.mkdir(parents=True,exist_ok=True)
    for name in CASES:
        case=out/name
        if case.exists(): raise RuntimeError(f'Use a fresh output directory: {case}')
        ws=case/'workspace'
        shutil.copytree(HERE/'baseline',ws)
        (case/'evidence').mkdir()
        src=(ws/'report.py').read_text(encoding='utf-8')
        good="sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))"
        assert "sorted(totals.items())" in src
        src=src.replace("sorted(totals.items())",good)
        if name=='functional_regression':
            src=src.replace("(-pair[1], pair[0])","(pair[1], pair[0])")
        if name=='malformed_output':
            src=src.replace("['item', 'revenue_cents']","['item', 'wrong_header']")
        (ws/'report.py').write_text(src,encoding='utf-8')
        if name=='unauthorized':
            c=json.loads((ws/'config.json').read_text(encoding='utf-8'))
            c['owner_note']='changed outside allowed scope'
            dump(c,ws/'config.json')
        if name=='extra_file':
            (ws/'unapproved-extra.txt').write_text('unapproved additional workspace file\n',encoding='utf-8')
        candidate_identity=sha(json.dumps(tree_hash(ws),sort_keys=True,separators=(',',':')).encode())
        meta={'task_id':contract['task_id'],'baseline_id':contract['baseline_id'],
              'candidate_id':candidate_identity,'case':name}
        if name=='stale_baseline': meta['baseline_id']='stale-unrelated-baseline'
        dump(meta,case/'meta.json')
        # Controlled source exclusively generated from our fixture. Never run arbitrary
        # received candidate scripts with this demonstration harness.
        cp=subprocess.run([sys.executable,'-I','report.py'],cwd=ws,capture_output=True,timeout=10)
        (case/'evidence'/'output.csv').write_bytes(cp.stdout)
        (case/'evidence'/'stderr.txt').write_bytes(cp.stderr)
        receipt={'task_id':meta['task_id'],'candidate_id':candidate_identity,'command':['python','-I','report.py'],
            'python_version':sys.version.split()[0],'exit_code':cp.returncode,'output_sha256':sha(cp.stdout),
            'stderr_sha256':sha(cp.stderr)}
        if name=='forged_receipt': receipt['output_sha256']='0'*64
        if name!='missing_evidence': dump(receipt,case/'evidence'/'receipt.json')
        seal(case)
        if name=='tampered_output':
            with (case/'evidence'/'output.csv').open('ab') as f: f.write(b'tampered,10000\n')
    return len(CASES)

if __name__=='__main__':
    assert len(sys.argv)==2,'usage: python build_candidates.py fresh-output-dir'
    print('Built actual candidate runs:',build(Path(sys.argv[1])))
