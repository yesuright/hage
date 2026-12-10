"""Self-review reproducibility for the closed synthetic HAGE P3 fixtures.
Do not use this harness to execute untrusted external candidates."""
import argparse,hashlib,json,shutil,subprocess,sys,tempfile
from pathlib import Path

import sys

if sys.flags.optimize:
    raise SystemExit("Refusing optimized Python: verification assertions must be enabled.")
ROOT=Path(__file__).resolve().parent
EXPECTED={
 'clean':{},'extra_file':{'G2':'FAIL'},'forged_receipt':{'G3':'FAIL'},
 'functional_regression':{'G4':'FAIL'},'malformed_output':{'G4':'FAIL'},
 'missing_evidence':{'G3':'BLOCKED'},'stale_baseline':{'G1':'FAIL'},
 'tampered_output':{'G0':'FAIL','G3':'FAIL','G4':'FAIL'},'unauthorized':{'G2':'FAIL'}}
def run(*args):
    subprocess.run([sys.executable,"-I",*map(str,args)],check=True)
def assert_summary(path):
    rows=json.loads(path.read_text(encoding='utf-8'))
    assert len(rows)==9 and {r['case'] for r in rows}==set(EXPECTED)
    for r in rows:
        diff={k:v for k,v in r['gates'].items() if v!='PASS'}
        assert diff==EXPECTED[r['case']],(r['case'],diff)
        assert r['all_technical_gates_pass']==(r['case']=='clean')
        assert r['functional_only_pass']==('G4' not in diff)
        assert r['actual_release_status']=='CANDIDATE'
    assert sum(not r['functional_only_pass'] for r in rows if r['case']!='clean')==3
    assert sum(not r['all_technical_gates_pass'] for r in rows if r['case']!='clean')==8
    print('PASS: 9 software cases; 8/8 seeded defects prevented; G4 alone 3/8')
def assert_visual(path):
    r=json.loads(path.read_text(encoding='utf-8'))
    assert set(r['candidates'])=={'A','B'}
    for v in r['candidates'].values():
        assert v['technical_pass'] and all(g=='PASS' for g in v['gates'].values())
        assert v['decoded_frames']==144 and v['duration_seconds']==6
        assert v['max_pixel_error']<=2
        assert v['owner_acceptance']=='PENDING' and v['release_status']=='CANDIDATE'
    print('PASS: both actual videos decoded/checked; human acceptance PENDING')
def manifest_check():
    p=ROOT/'SHA256SUMS.txt'; seen=set()
    for line in p.read_text(encoding='utf-8').splitlines():
        d,rel=line.split('  ',1); q=(ROOT/rel).resolve()
        assert q.is_relative_to(ROOT) and rel not in seen
        assert hashlib.sha256(q.read_bytes()).hexdigest()==d,rel
        seen.add(rel)
    files={f.relative_to(ROOT).as_posix() for f in ROOT.rglob('*') if f.is_file() and f!=p}
    assert files==seen,(files^seen)
    print('PASS: package manifest',len(seen),'files (excluding itself)')
def main():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--software-only',action='store_true')
    o=args.parse_args()
    manifest_check()
    assert_summary(ROOT/'evidence/software-review/summary.json')
    with tempfile.TemporaryDirectory(prefix='hage-p3-verify-') as tmp:
        t=Path(tmp)
        # Re-read the originally recorded evidence separately, then regenerate.
        run(ROOT/'software/review.py',ROOT/'evidence/software-candidates',t/'stored-reviewed')
        assert_summary(t/'stored-reviewed/summary.json')
        run(ROOT/'software/build_candidates.py',t/'candidates')
        run(ROOT/'software/review.py',t/'candidates',t/'fresh-reviewed')
        assert_summary(t/'fresh-reviewed/summary.json')
        if o.software_only:
            print('VISUAL NOT TESTED (--software-only); not a full pass')
        else:
            assert_visual(ROOT/'evidence/visual/review.json')
            shutil.copytree(ROOT/'evidence/visual',t/'stored-visual')
            run(ROOT/'visual/review.py',t/'stored-visual')
            assert_visual(t/'stored-visual/review.json')
            run(ROOT/'visual/generate.py',t/'fresh-visual')
            run(ROOT/'visual/review.py',t/'fresh-visual')
            assert_visual(t/'fresh-visual/review.json')
    print('P3 SOFTWARE-ONLY SELF CHECK PASS' if o.software_only else 'P3 FULL SELF CHECK PASS (not independent review)')
if __name__=='__main__': main()
