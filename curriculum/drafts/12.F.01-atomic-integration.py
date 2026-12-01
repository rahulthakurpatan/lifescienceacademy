#!/usr/bin/env python3
"""Apply 12.F.01 target-only release in a clean, freshly fetched main checkout.
Requires the audited chapter and QA record already copied from the recovery branch.
Does not push, force-update, or modify any unrelated files. Review diff, commit once,
then use a normal non-force push; if main advances, recreate from latest main.
"""
import json,re,subprocess
from pathlib import Path
N="12.F.01"
T="Biomass Removal and Cell Disruption Technologies"
F="biomass-removal-and-cell-disruption-technologies.html"
B="5cd8fca0412dfdc342f0a9504e5b5c2b2d941b48"
Q="curriculum/qa/12.F.01-publication-audit.md"
S="curriculum/subunit-12f-downstream-processing-node-map.md"
U="curriculum/unit-12-biochemical-engineering-industrial-biotechnology-subunit-map.md"
P="curriculum/academy-progress.json"
URL="https://rahulthakurpatan.github.io/lifescienceacademy/"+F
def git(*a): return subprocess.check_output(["git",*a],text=True).strip()
head=git("rev-parse","HEAD")
assert head==git("rev-parse","origin/main"), "Fetch and start from latest origin/main"
assert git("hash-object",F)==B, "Candidate blob mismatch"
assert B in Path(Q).read_text(encoding="utf-8"), "QA mismatch"
def read(p): return Path(p).read_text(encoding="utf-8")
def replace_once(text,old,new):
    assert text.count(old)==1, "Unexpected or already integrated content: "+old
    return text.replace(old,new)
i=read("index.html")
count=lambda x:len(re.findall(r'<span class="topic-code">[^<]+</span><span><strong><a href="',x))
oldcount=count(i)
i2=replace_once(i,f'<span class="topic-code">{N}</span><span><strong>{T}</strong>',f'<span class="topic-code">{N}</span><span><strong><a href="{F}">{T}</a></strong>')
assert count(i2)==oldcount+1
s=read("sitemap.xml")
assert URL not in s
s2=replace_once(s,"</urlset>",f'  <url><loc>{URL}</loc><lastmod>2026-12-01</lastmod></url>\n</urlset>')
note=f'\n\n## V11 recovery publication — 2026-12-01 — {N}\n- [Chapter](../{F}) — exact reviewed blob {B}.\n- [QA evidence](qa/12.F.01-publication-audit.md) — 95/100 internal gate, deployment verification pending.\n'
sub=replace_once(read(S),f"### {N} — {T}",f"### {N} — [{T}](../{F})")+note
unit=replace_once(read(U),f"- {N} — **{T}:**",f"- {N} — **[{T}](../{F}):**")+note
p=json.loads(read(P))
assert not p["quality_hold"] and p["publication_allowed"]
assert p["published_node_count"]==len(p["published_node_ids"])==oldcount
def add(a):
    assert N not in a
    return sorted(a+[N])
status="published_deployment_verification_pending"
next_id="12.F.03"
next_title="Membrane-Based Separation and Purification"
assert next_id not in p["published_node_ids"], "Recompute next pending from current curriculum"
assert p["next_pending_node_id"]==N, "Reconcile global next pending before release"
qa=dict(node_id=N,title=T,chapter_path=F,chapter_blob_sha=B,audited_source_blob_sha=B,original_recovered_blob_sha="684c67b08420014634487f7adeade57ab3822622",working_branch="draft/12f01-v11-recovery-20261201",working_commit_sha="128ecb5b4d1ff89b7c3506b3da32859f19713e94",audit_path=Q,publication_base_sha=head,review_date="2026-12-01",quality_score=95,academic_gate_passed=True,saved_html_audit_passed=True,teaching_words=14476,teaching_paragraphs=130,svg_count=12,table_count=2,question_count=50,part_b_count=25,part_c_count=25,misconception_count=16,active_recall_count=12,reference_count=7,status=status,review_provenance="Two internal review passes; exact saved candidate; browser/live verification pending.")
p["published_node_ids"]=add(p["published_node_ids"])
p["published_node_count"]=len(p["published_node_ids"])
p["unit12f_published_node_ids"]=add(p["unit12f_published_node_ids"])
u=p["unit_12"]; f=u["subunit_12f"]
for obj in (u,f):
    obj["published_node_ids"]=add(obj["published_node_ids"])
    obj["published_node_count"]=len(obj["published_node_ids"])
    if "previous_last_qa" in obj: obj["previous_last_qa"]=obj["last_qa"]
    obj.update(last_published_node_id=N,last_qa=qa,updated_at="2026-12-01",status=status,next_pending_node_id=next_id,next_pending_node_title=next_title,complete=False)
u["qa_by_node"][N]=qa
p["qa_history_by_node"][N]=qa
p["previous_last_qa"]=p["last_qa"]
p.update(updated_at="2026-12-01",unit="12",status=status,published=True,node_id=N,title=T,subunit="12.F",topic="Downstream Processing",slug=F[:-5],url=URL,next_pending_node_id=next_id,next_pending_node_title=next_title,main_baseline_sha=head,next_required_action="Verify GitHub Pages deployment and direct public chapter content",last_qa=qa,last_node_roadmap=S,next_topic_roadmap=S)
assert p["published_node_count"]==count(i2)
for path,data in {"index.html":i2,"sitemap.xml":s2,S:sub,U:unit,P:json.dumps(p,ensure_ascii=False,separators=(",",":"))+"\n"}.items():
    Path(path).write_text(data,encoding="utf-8")
print("Prepared target-only publication:",head,"menu count",oldcount,"->",count(i2))
