"""Isolated working-branch integration recovery for 12.A.06.
Run from the repository root after git fetch origin main.
Never changes main; writes only the current working tree. Review before committing.
"""
import json, pathlib, re, subprocess
ROOT = pathlib.Path(".")
NODE = "12.A.06"
TITLE = "Numerical Methods and Computational Problem Solving"
CHAPTER = "numerical-methods-and-computational-problem-solving.html"
AUDIT = "curriculum/qa/12.A.06-publication-audit.md"
BRANCH = "development/12-a-06-numerical-methods"
EXPECTED_CHAPTER = "45e3fe437539baafa3ad181532b138632061a640"
SITE = "https://rahulthakurpatan.github.io/lifescienceacademy/"
URL = SITE + CHAPTER

def git(*args):
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8")

if git("branch", "--show-current").strip() != BRANCH:
    raise SystemExit("Refusing to write outside the designated working branch")
base = git("rev-parse", "origin/main").strip()
if git("hash-object", CHAPTER).strip() != EXPECTED_CHAPTER:
    raise SystemExit("Chapter blob changed; repeat QA before publication")
if CHAPTER in git("ls-tree", "-r", "--name-only", base).splitlines():
    raise SystemExit("Target already exists on main; review existing publication")
index = git("show", f"{base}:index.html")
sitemap = git("show", f"{base}:sitemap.xml")
p = json.loads(git("show", f"{base}:curriculum/academy-progress.json"))
if p.get("quality_hold"):
    raise SystemExit("Active quality hold")
def menu(text):
    out = []
    for code, body in re.findall(r'<li><span class="topic-code">([^<]+)</span><span><strong>(.*?)</strong>', text):
        link = re.search(r'<a href="([^"]+)"', body)
        out.append((code, re.sub(r"<[^>]*>", "", body), link[1] if link else None))
    return out
old = menu(index)
linked = {code: href for code, _, href in old if href}
if set(linked) != set(p["published_node_ids"]) or len(linked) != p["published_node_count"]:
    raise SystemExit("Baseline menu/checkpoint mismatch")
tree_paths = set(git("ls-tree", "-r", "--name-only", base).splitlines())
if not set(linked.values()) <= tree_paths:
    raise SystemExit("Existing menu points to missing files")
needle = f'<li><span class="topic-code">{NODE}</span><span><strong>{TITLE}</strong>'
if index.count(needle) != 1 or URL in sitemap or NODE in linked:
    raise SystemExit("Target already linked or not unique")
index = index.replace(needle, f'<li><span class="topic-code">{NODE}</span><span><strong><a href="{CHAPTER}">{TITLE}</a></strong>')
old_locations = re.findall(r"<loc>(.*?)</loc>", sitemap)
assert sitemap.count("</urlset>") == 1
sitemap = sitemap.replace("</urlset>", f"  <url><loc>{URL}</loc><lastmod>2026-11-30</lastmod></url>\n</urlset>")
rows = menu(index)
new = {code: href for code, _, href in rows if href}
locations = re.findall(r"<loc>(.*?)</loc>", sitemap)
assert len(rows) == len(old)
assert len(new) == len(linked) + 1
assert all(new.get(k) == v for k, v in linked.items())
assert len(locations) == len(old_locations) + 1 == len(set(locations))
assert set(old_locations) <= set(locations)
assert all(SITE + href in locations for href in new.values())
qa = dict(node_id=NODE, title=TITLE, chapter_path=CHAPTER, chapter_blob_sha=EXPECTED_CHAPTER,
          working_branch=BRANCH, working_commit_sha="36c5f039173c86bc45a1aebfa7aba4ed1e912849",
          audit_path=AUDIT, quality_score=95, academic_gate_passed=True, saved_html_audit_passed=True,
          teaching_words=14255, teaching_words_whitespace=13336, teaching_paragraphs=129, teaching_sections=8,
          microtopics_covered=11, svg_count=10, graph_count=10, table_count=5, numerical_assertions_passed=65,
          questions_total=52, part_b_questions=22, part_c_questions=27, other_questions=3,
          answer_explanations=52, misconceptions=17, active_recall=14, reference_entries=11,
          status="published_deployment_verification_pending",
          review_provenance="Two internal reviews; saved HTML and numeric checks passed; browser/Pages pending")
def pending(prefix=""):
    return next(((code, name) for code,name,href in rows if code.startswith(prefix) and not href), (None,None))
def reconcile(previous, prefix=""):
    return [code for code in previous if code in new and code.startswith(prefix)] + [code for code in new if code.startswith(prefix) and code not in previous]
p["previous_last_qa"] = p["last_qa"]
p["last_qa"] = qa
p["qa_history_by_node"][NODE] = qa
p["published_node_ids"] = reconcile(p["published_node_ids"])
p["published_node_count"] = len(new)
pn, pt = pending()
p.update(updated_at="2026-11-30", unit="12", subunit="12.A", topic="Introductory Mathematics",
         node_id=NODE, title=TITLE, slug=CHAPTER.removesuffix(".html"), url=URL,
         status=qa["status"], published=True, publication_allowed=True, main_baseline_sha=base,
         next_pending_node_id=pn, next_pending_node_title=pt,
         next_required_action="Verify GitHub Pages deployment and live chapter",
         planned_node_count=48, planned_subunit_count=8,
         architecture_version="unit-12-biochemical-engineering-industrial-biotechnology-subunit-map",
         curriculum_roadmap="curriculum/unit-12-biochemical-engineering-industrial-biotechnology-subunit-map.md",
         last_node_roadmap="curriculum/subunit-12a-introductory-mathematics-node-map.md")
p["unit12a_published_node_ids"] = sorted(reconcile(p["unit12a_published_node_ids"], "12.A."))
u=p["unit_12"]
u["previous_last_qa"]=u["last_qa"]
u["last_qa"]=qa
u["qa_by_node"][NODE]=qa
u["published_node_ids"]=sorted(reconcile(u["published_node_ids"], "12."))
un,ut=pending("12.")
u.update(published_node_count=len(u["published_node_ids"]), last_published_node_id=NODE,
         updated_at="2026-11-30", status=qa["status"], next_pending_node_id=un, next_pending_node_title=ut,
         complete=len(u["published_node_ids"])==u["planned_node_count"])
sub=u["subunit_12a"]
sn,st=pending("12.A.")
sub.update(published_node_ids=p["unit12a_published_node_ids"], published_node_count=len(p["unit12a_published_node_ids"]),
           last_published_node_id=NODE, next_pending_node_id=sn, next_pending_node_title=st,
           complete=len(p["unit12a_published_node_ids"])==6,
           last_qa=dict(node_id=NODE,audit_path=AUDIT,quality_score=95,teaching_words=14255,status=qa["status"]),
           updated_at="2026-11-30",status=qa["status"])
assert set(p["published_node_ids"]) == set(new)
assert len(p["published_node_ids"]) == p["published_node_count"]
assert set(u["published_node_ids"]) == {x for x in new if x.startswith("12.")}
assert set(sub["published_node_ids"]) == {x for x in new if x.startswith("12.A.")}
assert set(linked) <= set(new)
ROOT.joinpath("index.html").write_text(index, encoding="utf-8")
ROOT.joinpath("sitemap.xml").write_text(sitemap, encoding="utf-8")
ROOT.joinpath("curriculum/academy-progress.json").write_text(json.dumps(p, ensure_ascii=False,separators=(",",":"))+"\n", encoding="utf-8")
ROOT.joinpath("curriculum/qa/12.A.06-reconciliation-base.txt").write_text(base+"\n", encoding="utf-8")
print(f"Verified integration prepared against {base}; published count {len(new)}, Unit 12 {u['published_node_count']}, 12.A {sub['published_node_count']}; main not modified.")
