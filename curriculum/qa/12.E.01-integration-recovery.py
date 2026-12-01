"""Recovery-only tool for 12.E.01, excluded from production.
Run in an isolated clean checkout of latest main, with the reviewed draft commit
fetched locally. Stages no commits, performs no push. Inspect diff and use a
non-force conditional publication after checking latest main again.
"""
import json, pathlib, re, subprocess
ROOT = pathlib.Path(".")
NODE = "12.E.01"
TITLE = "Industrial Enzymes and Fundamentals of Biocatalysis"
PAGE = "industrial-enzymes-and-fundamentals-of-biocatalysis.html"
AUDIT = "curriculum/qa/12.E.01-publication-audit.md"
CHECKPOINT = "curriculum/academy-progress.json"
DRAFT = "d2835d062b4ec3c781c77981daf4c8c8daecd769"
BRANCH = "draft/12-e-01-industrial-enzymes-20261130"
URL = "https://rahulthakurpatan.github.io/lifescienceacademy/" + PAGE
STATUS = "published_deployment_verification_pending"
def git(*args):
    return subprocess.check_output(["git", *args])
assert not git("status", "--porcelain").strip(), "Use a clean isolated checkout"
base = git("rev-parse", "HEAD").decode().strip()
assert base == git("rev-parse", "origin/main").decode().strip(), "Fetch and check out latest main first"
assert not (ROOT/PAGE).exists(), "Target already exists; audit rather than overwrite"
assert not (ROOT/AUDIT).exists(), "Target audit already exists; reconcile rather than overwrite"
index = (ROOT/"index.html").read_text(encoding="utf-8")
sitemap = (ROOT/"sitemap.xml").read_text(encoding="utf-8")
j = json.loads((ROOT/CHECKPOINT).read_text(encoding="utf-8"))
previous_global_next = j.get("next_pending_node_id")
assert not j.get("quality_hold"), "Existing quality hold requires review"
target = '<span class="topic-code">'+NODE+'</span><span><strong>'+TITLE+'</strong>'
assert index.count(target) == 1 and URL not in sitemap and NODE not in j["published_node_ids"]
def published(s):
    return re.findall(r'<span class="topic-code">([^<]+)</span><span><strong><a href="([^"]+)"', s)
old = published(index)
assert len(old) == len(set(x[0] for x in old)) == j["published_node_count"]
assert set(x[0] for x in old) == set(j["published_node_ids"])
index2 = index.replace(target, '<span class="topic-code">'+NODE+'</span><span><strong><a href="'+PAGE+'">'+TITLE+'</a></strong>')
new = published(index2)
assert set(new) == set(old) | {(NODE,PAGE)}
assert sitemap.count("</urlset>") == 1
sitemap2 = sitemap.replace("</urlset>", "  <url><loc>"+URL+"</loc><lastmod>2026-12-01</lastmod></url>\n</urlset>")
page = git("show", DRAFT+":"+PAGE)
audit = git("show", DRAFT+":"+AUDIT)
assert subprocess.check_output(["git","hash-object","--stdin"],input=page).decode().strip() == "f794b320a31860f636c0da611197bea80269aac8"
rec = dict(node_id=NODE,title=TITLE,chapter_path=PAGE,chapter_blob_sha="f794b320a31860f636c0da611197bea80269aac8",working_branch=BRANCH,working_commit_sha="2e047f17b74880c131d28a52d722a6cb1929cb3a",audit_path=AUDIT,quality_score=95,academic_gate_passed=True,saved_html_audit_passed=True,teaching_words=14415,teaching_words_whitespace=14309,teaching_paragraphs=112,teaching_sections=13,microtopics_covered=9,svg_count=11,graph_count=7,table_count=6,numerical_assertions_passed=55,questions_total=54,part_b_questions=25,part_c_questions=25,other_questions=4,answer_explanations=54,misconceptions=20,active_recall=18,reference_entries=14,status=STATUS,review_provenance="Two separate internal reviews; static audit; 55 numerical assertions; live checks pending.")
urec = {k:rec[k] for k in ("node_id","audit_path","quality_score","teaching_words","status")}
j["previous_last_qa"]=j["last_qa"]; j["last_qa"]=rec
j["qa_history_by_node"][NODE]=rec
j.update(updated_at="2026-12-01",unit="12",status=STATUS,published=True,node_id=NODE,title=TITLE,subunit="12.E",topic="Enzymes and Microbial Technology",slug=PAGE[:-5],published_node_count=len(new),publication_allowed=True,main_baseline_sha=base,quality_hold=False,next_required_action="Verify GitHub Pages deployment and live chapter",last_node_roadmap="curriculum/subunit-12e-enzymes-microbial-technology-node-map.md",url=URL)
j["published_node_ids"]=[x[0] for x in new]
u=j["unit_12"]
u["previous_last_qa"]=u["last_qa"]; u["last_qa"]=urec; u["qa_by_node"][NODE]=urec
u["published_node_ids"]=[x[0] for x in new if x[0].startswith("12.")]
u.update(published_node_count=len(u["published_node_ids"]),last_published_node_id=NODE,updated_at="2026-12-01",status=STATUS)
eids=[x[0] for x in new if x[0].startswith("12.E.")]
j["unit12e_published_node_ids"]=eids; j["unit12e_planned_node_count"]=6
e=u.get("subunit_12e",{})
e.update(published_node_ids=eids,published_node_count=len(eids),planned_node_count=6,last_published_node_id=NODE,last_qa=urec,updated_at="2026-12-01",status=STATUS,complete=len(eids)==6)
def pending(prefix):
    for m in re.finditer(r'<span class="topic-code">([^<]+)</span><span><strong>([^<]+)</strong>', index2):
        if m[1].startswith(prefix):
            return m[1],m[2]
    return None,None
e["next_pending_node_id"],e["next_pending_node_title"]=pending("12.E.")
u["subunit_12e"]=e
u["next_pending_node_id"],u["next_pending_node_title"]=pending("12.")
j["next_pending_node_id"],j["next_pending_node_title"]=pending("")
u["complete"]=len(u["published_node_ids"])==u["planned_node_count"]
if j["next_pending_node_id"] != previous_global_next:
    raise RuntimeError("Global next node changed; reconcile next_topic_roadmap explicitly before publishing.")
assert len(set(j["published_node_ids"]))==j["published_node_count"]
(ROOT/PAGE).write_bytes(page)
(ROOT/AUDIT).parent.mkdir(parents=True,exist_ok=True)
(ROOT/AUDIT).write_bytes(audit)
(ROOT/"index.html").write_text(index2,encoding="utf-8")
(ROOT/"sitemap.xml").write_text(sitemap2,encoding="utf-8")
(ROOT/CHECKPOINT).write_text(json.dumps(j,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
print("Prepared five files; production unchanged. Review, audit, commit atomically and use non-force push only if current main remains baseline:",base)
