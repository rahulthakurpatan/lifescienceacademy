#!/usr/bin/env python3
"""Prepare a reconciled 11.F.04 publication in an isolated, clean Git worktree.
Does not commit, push or deploy. Run only after fetching origin/main.
Requires the original audited chapter and audit from the existing draft ref.
"""
import json
import re
import subprocess
from pathlib import Path

NODE = "11.F.04"
TITLE = "Ligand-Based Drug Design and Structure–Activity Relationships"
SLUG = "ligand-based-drug-design-and-structure-activity-relationships"
CHAPTER = SLUG + ".html"
URL = "https://rahulthakurpatan.github.io/lifescienceacademy/" + CHAPTER
AUDIT = "curriculum/qa/11.F.04-publication-audit.md"
DRAFT = "origin/draft/11-f-04-ligand-based-qsar"
EXPECTED_BLOB = "b8a623fd3cfe55bfeb3e328b309e2069f8e7a49d"
PROGRESS = Path("curriculum/academy-progress.json")

def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8").strip()

assert git("status", "--porcelain") == "", "Use a clean isolated worktree"
head = git("rev-parse", "HEAD")
assert head == git("rev-parse", "origin/main"), "Worktree must start at latest fetched origin/main"
assert git("branch", "--show-current") not in ("main", ""), "Use an isolated recovery branch"
assert not Path(CHAPTER).exists(), "Target already exists; inspect instead of overwriting"
assert git("rev-parse", DRAFT + ":" + CHAPTER) == EXPECTED_BLOB, "Draft changed: repeat audit"
chapter_bytes = subprocess.check_output(["git", "show", DRAFT + ":" + CHAPTER])
chapter = chapter_bytes.decode("utf-8")
audit = subprocess.check_output(["git", "show", DRAFT + ":" + AUDIT]).decode("utf-8")
index = Path("index.html").read_text(encoding="utf-8")
sitemap = Path("sitemap.xml").read_text(encoding="utf-8")
progress = json.loads(PROGRESS.read_text(encoding="utf-8"))
assert not progress.get("quality_hold"), "Resolve active quality hold first"
row_pattern = r'<li><span class="topic-code">([^<]+)</span><span><strong>(.*?)</strong>'
def rows(html):
    return re.findall(row_pattern, html, re.S)
def published(rows_):
    return [code for code, value in rows_ if value.startswith("<a ")]
old_rows = rows(index)
old = published(old_rows)
old_urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
assert len(old) == len(set(old)) == progress["published_node_count"]
assert set(old) == set(progress["published_node_ids"])
assert len(old_urls) == len(old) + 1 and len(set(old_urls)) == len(old_urls)
assert NODE not in old and URL not in old_urls
needle = f'<li><span class="topic-code">{NODE}</span><span><strong>{TITLE}</strong>'
replacement = f'<li><span class="topic-code">{NODE}</span><span><strong><a href="{CHAPTER}">{TITLE}</a></strong>'
assert index.count(needle) == 1
new_index = index.replace(needle, replacement, 1)
assert sitemap.count("</urlset>") == 1
new_sitemap = sitemap.replace("</urlset>", f"  <url><loc>{URL}</loc><lastmod>2026-11-30</lastmod></url>\n</urlset>")
new_rows = rows(new_index)
new_ids = published(new_rows)
assert set(new_ids) == set(old) | {NODE} and len(new_ids) == len(old) + 1
assert set(re.findall(r"<loc>(.*?)</loc>", new_sitemap)) == set(old_urls) | {URL}

qa = dict(node_id=NODE, title=TITLE, chapter_path=CHAPTER, chapter_blob_sha=EXPECTED_BLOB,
          working_branch="draft/11-f-04-ligand-based-qsar",
          working_commit_sha="c9a516a57657287a292455db0c8f8123d6a91095",
          publication_base_sha=head, review_date="2026-11-30", quality_score=95,
          academic_gate_passed=True, saved_html_audit_passed=True, teaching_words=13404,
          teaching_words_whitespace=13308, teaching_paragraphs=148, teaching_sections=22,
          microtopics_covered=9, svg_count=10, graph_count=5, table_count=4,
          numerical_assertions_passed=31, questions_total=50, part_b_questions=25,
          part_c_questions=25, other_questions=0, answer_explanations=50, misconceptions=17,
          active_recall=14, reference_entries=14, audit_path=AUDIT,
          status="published_deployment_verification_pending",
          review_provenance="Existing same-blob academic/editorial audit; independently verified saved HTML metrics, keys, anchors, syllabus and reciprocal menu-based navigation. Browser runtime and exhaustive HTTP link checks pending.")
def set_next(obj, prefix):
    pending = next(((code, value) for code, value in new_rows if code.startswith(prefix) and not value.startswith("<a ")), (None, None))
    obj["next_pending_node_id"], obj["next_pending_node_title"] = pending

u = progress["unit_11"]
s = u["subunit_11f"]
unit_ids = [x for x in new_ids if x.startswith("11.")]
sub_ids = [x for x in new_ids if x.startswith("11.F.")]
progress["published_node_ids"] = new_ids
progress["published_node_count"] = len(new_ids)
progress["unit11f_published_node_ids"] = sub_ids
progress["qa_history_by_node"][NODE] = qa
u["previous_last_qa"] = u.get("last_qa")
u["qa_by_node"][NODE] = qa
for obj, ids, prefix in ((u, unit_ids, "11."), (s, sub_ids, "11.F.")):
    obj.update(published_node_ids=ids, published_node_count=len(ids),
               last_published_node_id=NODE, last_qa=qa, updated_at="2026-11-30",
               status=qa["status"], complete=len(ids)==obj["planned_node_count"])
    set_next(obj, prefix)
progress["previous_last_qa"] = progress.get("last_qa")
progress.update(last_qa=qa, updated_at="2026-11-30", unit="11", subunit="11.F",
                topic="Drug Design", node_id=NODE, title=TITLE, slug=SLUG, url=URL,
                status=qa["status"], main_baseline_sha=head,
                planned_node_count=u["planned_node_count"], planned_subunit_count=u["planned_subunit_count"],
                architecture_version="unit-11-bioinformatics-computational-biology-subunit-map",
                curriculum_roadmap="curriculum/unit-11-bioinformatics-computational-biology-subunit-map.md",
                next_required_action="Verify GitHub Pages deployment and live chapter")
set_next(progress, "")
audit += f"\n## Recovery verification — 2026-11-30\n\nReconciled against {head}; published-node total {len(old)} → {len(new_ids)}. Original chapter blob unchanged. The nine named scope items are grouped into eight matrix rows. No live claim.\n"
out = json.dumps(progress, ensure_ascii=False, separators=(",", ":"))
assert json.loads(out)["published_node_count"] == len(new_ids)
Path(CHAPTER).write_bytes(chapter_bytes)
Path(AUDIT).parent.mkdir(parents=True, exist_ok=True)
Path(AUDIT).write_text(audit, encoding="utf-8")
Path("index.html").write_text(new_index, encoding="utf-8")
Path("sitemap.xml").write_text(new_sitemap, encoding="utf-8")
PROGRESS.write_text(out, encoding="utf-8")
assert git("hash-object", CHAPTER) == EXPECTED_BLOB
print(f"Prepared five files on isolated worktree: {len(old)} → {len(new_ids)}. Review diff; fetch main again and reconcile if advanced. No production commit or push performed.")
