#!/usr/bin/env python3
"""Recovery only. Run in a clean clone at production baseline after applying staged commit with cherry-pick --no-commit.
Does not commit or push. Aborts if published-node inventory differs.
"""
import json, pathlib, re, subprocess
base="2b399aed62f5b0819dae9ee7c69efbfe9853b51d"
node="12.D.06"
title="Oxygen Transfer, Aeration, Agitation and Fluid Rheology"
page="oxygen-transfer-aeration-agitation-and-fluid-rheology.html"
path=pathlib.Path("curriculum/academy-progress.json")
head=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
assert head==base, "Main advanced; reconcile against latest main rather than use stale patch"
chapter=pathlib.Path(page).read_bytes()
assert subprocess.check_output(["git","hash-object",page],text=True).strip()=="b70b9683f598da6ab83cb7fe3f4477f7e2087b72", "Chapter differs"
g=json.loads(path.read_text(encoding="utf-8"))
assert not g["quality_hold"] and node not in g["published_node_ids"]
assert len(g["published_node_ids"])==669 and len(g["unit_12"]["published_node_ids"])==26
menu=pathlib.Path("index.html").read_text(encoding="utf-8")
linked=re.findall(r'<span class="topic-code">([^<]+)</span><span><strong><a href="([^"]+)"',menu)
assert set(x[0] for x in linked)==set(g["published_node_ids"])|{node}
assert len(linked)==670
q=dict(node_id=node,title=title,chapter_path=page,chapter_blob_sha="b70b9683f598da6ab83cb7fe3f4477f7e2087b72",academic_source_blob_sha="790d9d2c864deeba67f7cacc544c8fb78d262d7d",working_branch="recovery/12-d-06-atomic-2b399aed",audit_path="curriculum/qa/12.D.06-publication-audit.md",publication_base_sha=base,review_date="2026-12-01",quality_score=95,academic_gate_passed=True,saved_html_audit_passed=True,teaching_words=14495,teaching_paragraphs=156,microtopics_covered=9,svg_count=10,graph_count=5,table_count=5,worked_numerical_examples=8,questions_total=50,part_b_questions=20,part_c_questions=20,other_questions=10,answer_explanations=50,misconceptions=15,active_recall=12,reference_entries=10,status="published_deployment_verification_pending",review_provenance="Internal review; exact saved blob static audit; no browser test, external review or direct current MP SET PDF.")
def add(values):
    return sorted(set(values)|{node},key=lambda s:(int(s.split(".")[0]),s.split(".")[1],int(s.split(".")[2])))
g["published_node_ids"]=add(g["published_node_ids"])
g["published_node_count"]=len(g["published_node_ids"])
g["unit12d_published_node_ids"]=add(g["unit12d_published_node_ids"])
u=g["unit_12"]; d=u["subunit_12d"]
for v in [u,d]:
    v["published_node_ids"]=add(v["published_node_ids"])
    v["published_node_count"]=len(v["published_node_ids"])
    v["previous_last_qa"]=v["last_qa"]
    v.update(last_qa=q,last_published_node_id=node,updated_at="2026-12-01",status=q["status"],complete=False)
d.update(next_pending_node_id="12.D.07",next_pending_node_title="Industrial Fermentation and Microbial Product Technology")
u["qa_by_node"][node]=q
g["qa_history_by_node"][node]=q
g["previous_last_qa"]=g["last_qa"]
g.update(last_qa=q,node_id=node,title=title,slug=page[:-5],unit="12",subunit="12.D",topic="Bioprocess Engineering and Technology",url="https://rahulthakurpatan.github.io/lifescienceacademy/"+page,published=True,status=q["status"],main_baseline_sha=base,publication_allowed=True,updated_at="2026-12-01",last_node_roadmap="curriculum/subunit-12d-bioprocess-engineering-technology-node-map.md",curriculum_roadmap="curriculum/unit-12-biochemical-engineering-industrial-biotechnology-subunit-map.md",next_required_action="Verify GitHub Pages deployment and live chapter")
assert (g["published_node_count"],u["published_node_count"],d["published_node_count"])==(670,27,6)
path.write_text(json.dumps(g,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("Checkpoint reconciled: 670/723, unit 12 27/48, 12.D 6/8. Review diff before atomic commit; never force push.")
