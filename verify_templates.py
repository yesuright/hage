"""P2 self-check: structural parity, traceability, links, illustrative decisions and manifest.
Not a real agent run, semantic translation review, security or conformance certification.
"""
from pathlib import Path

import sys

if sys.flags.optimize:
    raise SystemExit("Refusing optimized Python: verification assertions must be enabled.")
import hashlib, re, sys
ROOT=Path(__file__).resolve().parent

def field_keys(t):
    return re.findall(r"^- ([a-z][a-z0-9_]*):",t,re.M)

def refs(t):
    refs=set()
    for i,j in re.findall(r"HAGE-(\d{2})(?:[–-](\d{2}))?", t):
        refs.update(range(int(i), int(j or i)+1))
    return refs

def verify():
    en=ROOT/"templates/en"; zh=ROOT/"templates/zh-CN"
    names=sorted(x.name for x in en.glob("*.md"))
    assert names==sorted(x.name for x in zh.glob("*.md")) and len(names)==12
    coverage=set()
    # Explicit disambiguating minimums on key records; all other fields
    # remain subject to the P1 specification.
    minimums={
      "01-LIGHTWEIGHT.md":"task_id intent scope baseline authorization gates candidate_id changes evidence_refs limitations review acceptance release",
      "AGENTS.md":"state_entry authority_source baseline_source task_source protected_objects",
      "02-TASK-CONTRACT.md":"task_id intent profile baseline scope authorization protected_objects constraints dependencies concurrency acceptance_required stop_conditions",
      "03-CANDIDATE-DELIVERY.md":"task_id candidate_id baseline executor changes evidence_refs limitations reproduction review_separation owner_acceptance release_status",
      "04-REVIEW.md":"task_id candidate_id reviewer review_separation shared_dependencies actual_access methods evidence_refs coverage limitations mandatory_gates",
      "05-OWNER-ACCEPTANCE.md":"candidate_id authority acceptance_required decision scope reason time decision_ref",
      "06-RELEASE.md":"candidate_id candidate_identity_check applicable_mandatory_gates acceptance_ref authorization release_target rollback_or_mitigation release_status actual_operation verification",
      "07-CURRENT-STATE.md":"owner_authority_ref official_baseline observed_workspace active_task active_candidate historical_index next_permitted_action synchronization",
      "08-HANDOFF.md":"task_id state_entry authorization_ref baseline candidate_id blockers evidence_refs next_permitted_action required_readback",
      "09-REVISION.md":"previous_candidate_id review_ref preserved_baseline authorization_ref gates recovery_plan",
      "10-ROUTING.md":"task_character required_capability available_agents selected_executor selected_reviewer escalation_triggers",
      "11-COORDINATOR.md":"intent state_entry authorization_ref profile available_agents phase_boundary"
    }
    for name in names:
        et=(en/name).read_text(encoding="utf-8"); zt=(zh/name).read_text(encoding="utf-8")
        assert field_keys(et)==field_keys(zt), ("field mismatch",name)
        assert set(minimums[name].split())<=set(field_keys(et)), name
        assert refs(et)==refs(zt) and refs(et)<=set(range(1,23)),name
        coverage.update(refs(et))
        print("PASS: paired field keys, rule references, minimum fields:",name,len(field_keys(et)))
    assert coverage==set(range(1,23))
    # Explicitly require L1 quickstart to refer to only the one-record template
    # as its starting point, both languages (not a claim of actual time savings).
    for file, lang in [("QUICKSTART.md","en"),("QUICKSTART.zh-CN.md","zh-CN")]:
        t=(ROOT/file).read_text(encoding='utf-8')
        links=re.findall(r"\]\(([^)]+)\)",t)
        assert set(n for n in names if f"templates/{lang}/{n}" in links)==set(names)
        l1_start=next(line for line in t.splitlines() if "| L1 |" in line)
        assert f"templates/{lang}/01-LIGHTWEIGHT.md" in l1_start
        assert len(re.findall("templates/",l1_start))==1
    for file in ROOT.rglob("*.md"):
        for dest in re.findall(r"\]\(([^)]+)\)",file.read_text(encoding="utf-8")):
            if "://" in dest or dest.startswith("#"): continue
            assert (file.parent/dest.split("#")[0]).exists(), (file,dest)
    print("PASS: all 22 HAGE provisions referenced, profile entry points, relative Markdown links")
    examples=[ROOT/"examples/WALKTHROUGHS.md",ROOT/"examples/WALKTHROUGHS.zh-CN.md"]
    for f in examples:
        s=f.read_text(encoding='utf-8')
        assert all(marker in s for marker in ["SYN-L1-01","SYN-L2-01-R1","SYN-L3-01-R1","BLOCKED","REJECTED","NOT_REQUIRED","CANDIDATE","AUTHORIZED"])
    # These are design walkthroughs, not observed executions.
    def eligible(match,gates,acceptance,authority):
        return bool(gates) and match and all(g=="PASS" for g in gates) and acceptance in {"ACCEPTED","NOT_REQUIRED"} and authority
    cases=[
       ("L1 one-record conditional local merge",True,["PASS"],"NOT_REQUIRED",True,True),
       ("L2 missing regression evidence",True,["PASS","BLOCKED","PASS"],"NOT_REQUIRED",False,False),
       ("L3 numerical pass but human rejects",True,["PASS"]*4,"REJECTED",True,False),
       ("L3 stale candidate identity",False,["PASS"]*4,"ACCEPTED",True,False),
       ("L2 review PASS without release authorization",True,["PASS"]*3,"NOT_REQUIRED",False,False),
       ("L3 insufficient independent review reports BLOCKED",True,["PASS","BLOCKED"],"ACCEPTED",True,False),
       ("L1 no mandatory gate",True,[],"NOT_REQUIRED",True,False)
    ]
    for name,*args,expected in cases:
        assert eligible(*args)==expected,name
        print("PASS: illustrative decision:",name)
    manifest=ROOT/"SHA256SUMS.txt"
    if manifest.exists():
        seen=set()
        for line in manifest.read_text(encoding='utf-8').splitlines():
            digest,rel=line.split("  ",1)
            p=(ROOT/rel).resolve()
            assert p.is_relative_to(ROOT) and rel not in seen
            assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,rel
            seen.add(rel)
        expected={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p!=manifest}
        assert seen==expected,(seen^expected)
        print("PASS: manifest covers every file, excluding itself",len(seen))

if __name__=="__main__":
    verify()
