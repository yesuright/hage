"""Frozen internal candidate self-check. Not independent certification."""
import argparse,subprocess,sys
from pathlib import Path

import sys

if sys.flags.optimize:
    raise SystemExit("Refusing optimized Python: verification assertions must be enabled.")
ROOT=Path(__file__).resolve().parent
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--software-only',action='store_true')
    args=parser.parse_args()
    subprocess.run([sys.executable,"-I",str(ROOT/'verify_templates.py')],check=True)
    cmd=[sys.executable,"-I",str(ROOT/'examples/runnable/VERIFY.py')]
    if args.software_only: cmd.append('--software-only')
    subprocess.run(cmd,check=True)
    print('INTEGRATED CANDIDATE SOFTWARE-ONLY SELF CHECK PASS; visual skipped' if args.software_only else 'INTEGRATED CANDIDATE FULL SELF CHECK PASS; not independent review')
if __name__=='__main__': main()
