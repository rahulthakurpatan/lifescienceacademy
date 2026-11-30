"""Recover 12.E.05 integration on a clean, current main-based worktree.
Do not merge the draft branch as-is. Copy the validated chapter and audit into
the new worktree first, then run this script, inspect the diff, run tests, and
publish all five files in one non-force commit. This script never pushes.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import xml.etree.ElementTree as ET
from datetime import date

root = pathlib.Path(__file__).resolve().parents[2]
node = "12.E.05"
title = "Immobilised Enzyme Kinetics and Reactor Engineering"
slug = "immobilised-enzyme-kinetics-and-reactor-engineering"
chapter = slug + ".html"
audit = "curriculum/qa/12.E.05-publication-audit.md"
url = "https://rahulthakurpatan.github.io/lifescienceacademy/" + chapter
expected_blob = "44e679b17d4b7bd6f131afdbebcced19da5ddf2d"
def git(*args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()
def read(path):
    return (root / path).read_text(encoding="utf-8")
def write(path, text):
    (root / path).write_text(text, encoding="utf-8")

# Fetch first. Refuse to work from a stale main baseline.
subprocess.run(["git", "fetch", "origin", "main"], cwd=root, check=True)
base = git("rev-parse", "origin/main")
assert git("rev-parse", "HEAD") == base, "Use a new worktree based exactly on origin/main"
assert not git("diff", "--name-only", "HEAD", "--", "index.html", "sitemap.xml", "curriculum/academy-progress.json"), "Shared files must begin unchanged"
assert git("hash-object", chapter) == expected_blob, "Validated chapter changed"
assert (root / audit).is_file()
idx, site = read("index.html"), read("sitemap.xml")
cp = json.loads(read("curriculum/academy-progress.json"))
assert not cp.get("quality_hold"), "Resolve current quality hold first"
row = f'<li><span class="topic-code">{node}</span><span><strong>{title}</strong> — Free versus immobilised kinetics, apparent Michaelis–Menten parameters, batch and continuous reactors, packed/fluidised beds, residence time, conversion and deactivation.</span></li>'
assert idx.count(row) == 1 and url not in site, "Target already published or curriculum changed; inspect manually"
ids = lambda s: re.findall(r'<li><span class="topic-code">([^<]+)</span><span><strong><a href="[^"]+">', s)
old_ids = ids(idx)
assert len(set(old_ids)) == len(old_ids)
assert set(old_ids) == set(cp["published_node_ids"])
assert cp["published_node_count"] == len(old_ids)
idx2 = idx.replace(row, row.replace(f"<strong>{title}</strong>", f'<strong><a href="{chapter}">{title}</a></strong>'))
new_ids = ids(idx2)
assert set(new_ids) == set(old_ids) | {node}
assert len(new_ids) == len(old_ids) + 1
today = date.today().isoformat()
site2 = site.replace("</urlset>", f"  <url><loc>{url}</loc><lastmod>{today}</lastmod></url>\n</urlset>")
def locs(xml):
    return [e.text for e in ET.fromstring(xml).iter() if e.tag.split("}")[-1] == "loc"]
assert len(locs(site2)) == len(locs(site)) + 1
assert set(locs(site2)) == set(locs(site)) | {url}
status = "published_deployment_verification_pending"
q = dict(node_id=node, title=title, chapter_path=chapter, chapter_blob_sha=expected_blob, working_branch="draft/12e05-immobilised-enzyme-kinetics", working_commit_sha="52339832c063378abdeb15200c78747cbf41ed68", audit_path=audit, quality_score=95, academic_gate_passed=True, saved_html_audit_passed=True, teaching_words=14118, teaching_words_whitespace=13977, teaching_paragraphs=132, teaching_sections=10, microtopics_covered=8, svg_count=12, graph_count=7, table_count=5, numerical_assertions_passed=29, questions_total=54, part_b_questions=25, part_c_questions=25, other_questions=4, answer_explanations=54, misconceptions=18, active_recall=18, reference_entries=10, status=status, review_provenance="Two internal review passes and static audit; no external peer review or browser rendering test")
qs = dict(node_id=node, audit_path=audit, quality_score=95, teaching_words=14118, status=status)
cp["previous_last_qa"] = cp["last_qa"]
cp["last_qa"] = q
cp["qa_history_by_node"][node] = q
cp.update(updated_at=today, unit="12", status=status, published=True, node_id=node, title=title, subunit="12.E", topic="Enzymes and Microbial Technology", slug=slug, url=url, main_baseline_sha=base, published_node_count=len(new_ids), published_node_ids=new_ids, last_node_roadmap="curriculum/subunit-12e-enzymes-microbial-technology-node-map.md", next_required_action="Verify GitHub Pages deployment and live chapter content for 12.E.05")
u = cp["unit_12"]
u["previous_last_qa"] = u["last_qa"]
u["last_qa"] = qs
u["qa_by_node"][node] = qs
unit_ids = [x for x in new_ids if x.startswith("12.")]
sub_ids = [x for x in unit_ids if x.startswith("12.E.")]
u.update(published_node_ids=unit_ids, published_node_count=len(unit_ids), last_published_node_id=node, updated_at=today, status=status, complete=len(unit_ids)==u["planned_node_count"])
all_nodes = re.findall(r'<span class="topic-code">([^<]+)</span><span><strong>(?:<a href="[^"]+">)?([^<]+)', idx2)
def next_node(prefix):
    return next(((x,t) for x,t in all_nodes if x.startswith(prefix) and x not in new_ids), (None,None))
for obj,prefix in [(cp,""),(u,"12.")]:
    obj["next_pending_node_id"],obj["next_pending_node_title"]=next_node(prefix)
sub = u.setdefault("subunit_12e",{})
sub.update(published_node_ids=sub_ids,published_node_count=len(sub_ids),planned_node_count=6,last_published_node_id=node,complete=len(sub_ids)==6,last_qa=qs,updated_at=today,status=status)
sub["next_pending_node_id"],sub["next_pending_node_title"]=next_node("12.E.")
cp["unit12e_published_node_ids"]=sub_ids
cp["unit12e_planned_node_count"]=6
# Other shared roadmap metadata may have changed concurrently; verify it in the diff.
assert set(cp["published_node_ids"]) == set(old_ids) | {node}
assert git("rev-parse", "origin/main") == base
write("index.html",idx2)
write("sitemap.xml",site2)
write("curriculum/academy-progress.json",json.dumps(cp,ensure_ascii=False,separators=(",",":"))+"\n")
print("Prepared",node,"against",base,"with",len(new_ids),"published nodes. Review all changes; fetch main again before atomic non-force publication.")
