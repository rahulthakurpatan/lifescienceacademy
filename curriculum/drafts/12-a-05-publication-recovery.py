#!/usr/bin/env python3
"""Prepare 12.A.05 publication against a fresh, clean local main checkout.

This recovery utility is not a publication or deployment claim. It makes
the five scoped changes locally, leaving commit/push to a reviewed,
non-force atomic Git update. Run only after fetching the recovery branch
and latest main; do not use stale prepared menu/sitemap blobs.
"""
import json
import re
import subprocess
from pathlib import Path

NODE = "12.A.05"
TITLE = "Linear Algebra and Matrix-Based Biological Analysis"
CHAPTER = "linear-algebra-and-matrix-based-biological-analysis.html"
AUDIT = "curriculum/qa/12.A.05-publication-audit.md"
CHECKPOINT = "curriculum/academy-progress.json"
URL = "https://rahulthakurpatan.github.io/lifescienceacademy/" + CHAPTER
BRANCH = "draft/recovery-12-a-05-linear-algebra-20261130"
CHAPTER_BLOB = "c755c124f8cde8e0cb18917f2fdb2944b4609e1f"
AUDIT_BLOB = "0f9edb386dfd14af948f6f9696b7b5d0e5ac7a87"

def git(*args):
    return subprocess.check_output(["git", *args])

def ensure(ok, message):
    if not ok:
        raise RuntimeError(message)

def rows(html):
    pattern = r'<li><span class="topic-code">([^<]+)</span><span><strong>(.*?)</strong>'
    result = []
    for code, raw in re.findall(pattern, html, re.S):
        href = re.search(r'href="([^"]+)"', raw)
        result.append((code, re.sub(r"<[^>]+>", "", raw), href.group(1) if href else None))
    return result

def prepare():
    ensure(git("branch", "--show-current").decode().strip() == "main", "Use main checkout.")
    ensure(not git("status", "--porcelain").strip(), "Use a clean worktree; preserve concurrent changes.")
    head = git("rev-parse", "HEAD").decode().strip()
    ensure(head == git("rev-parse", "origin/main").decode().strip(), "Fetch/reconcile origin/main first.")
    ensure(not Path(CHAPTER).exists() and not Path(AUDIT).exists(), "Target/audit already exists: inspect it, do not overwrite.")
    chapter = git("cat-file", "blob", CHAPTER_BLOB)
    audit = git("cat-file", "blob", AUDIT_BLOB)
    menu = Path("index.html").read_text(encoding="utf-8")
    sitemap = Path("sitemap.xml").read_text(encoding="utf-8")
    raw = Path(CHECKPOINT).read_text(encoding="utf-8")
    p = json.loads(raw)
    old = rows(menu)
    active = {code: href for code, _, href in old if href}
    ensure(not p.get("quality_hold"), "Active quality hold requires inspection.")
    ensure(len(active) == p["published_node_count"] == len(p["published_node_ids"])
           and set(active) == set(p["published_node_ids"]), "Existing counters inconsistent.")
    ensure(NODE not in active and URL not in sitemap, "Target already integrated.")
    ensure(all(Path(h).is_file() and ("https://rahulthakurpatan.github.io/lifescienceacademy/" + h) in sitemap
               for h in active.values()), "Existing publication links or sitemap inconsistent.")
    marker = f'<li><span class="topic-code">{NODE}</span><span><strong>{TITLE}</strong>'
    ensure(menu.count(marker) == 1, "Target menu marker not unique.")
    new_menu = menu.replace(marker, f'<li><span class="topic-code">{NODE}</span><span><strong><a href="{CHAPTER}">{TITLE}</a></strong>')
    ensure(sitemap.count("</urlset>") == 1, "Unexpected sitemap structure.")
    new_sitemap = sitemap.replace("</urlset>", f"  <url><loc>{URL}</loc><lastmod>2026-11-30</lastmod></url>\n</urlset>")
    new = rows(new_menu)
    linked = {code: href for code, _, href in new if href}
    ensure(len(new) == len(old) and len(linked) == len(active)+1 and
           all(linked.get(k) == v for k, v in active.items()) and linked[NODE] == CHAPTER,
           "Publication link regression.")
    ids = list(linked)
    def pending(prefix=""):
        return next(((code, title) for code, title, href in new if code.startswith(prefix) and not href), (None, None))
    global_next, unit_next, sub_next = pending(), pending("12."), pending("12.A.")
    uids = [x for x in ids if x.startswith("12.")]
    sids = [x for x in ids if x.startswith("12.A.")]
    status = "published_deployment_verification_pending"
    qa = dict(node_id=NODE, title=TITLE, chapter_path=CHAPTER, chapter_blob_sha=CHAPTER_BLOB,
              working_branch=BRANCH, working_commit_sha="2ae45e3e513ea9d189d96c1570337b606163f428",
              audit_path=AUDIT, quality_score=95, academic_gate_passed=True, saved_html_audit_passed=True,
              teaching_words=13659, teaching_words_whitespace=13024, teaching_paragraphs=97,
              microtopics_covered=10, svg_count=12, graph_count=3, table_count=4, worked_examples=35,
              questions_total=54, part_b_questions=20, part_c_questions=24, other_questions=10,
              misconceptions=17, active_recall=12, references=7, numerical_assertions_passed=72,
              status=status, review_provenance="Internal two-pass and saved HTML static QA; runtime and deployment unverified")
    short = dict(node_id=NODE, audit_path=AUDIT, quality_score=95, teaching_words=13659, status=status)
    p["previous_last_qa"] = p.get("last_qa")
    p.update(updated_at="2026-11-30", unit="12", status=status, published=True, node_id=NODE,
             title=TITLE, subunit="12.A", topic="Introductory Mathematics", slug=CHAPTER.removesuffix(".html"),
             url=URL, next_pending_node_id=global_next[0], next_pending_node_title=global_next[1],
             published_node_count=len(ids), publication_allowed=True, main_baseline_sha=head,
             quality_hold=False, next_required_action="Verify GitHub Pages deployment and live chapter",
             last_qa=qa, published_node_ids=ids, unit12a_published_node_ids=sids, unit12a_planned_node_count=6)
    p.setdefault("qa_history_by_node", {})[NODE] = qa
    u = p["unit_12"]
    u["previous_last_qa"] = u.get("last_qa")
    u.update(published_node_ids=uids, published_node_count=len(uids), last_published_node_id=NODE,
             updated_at="2026-11-30", status=status, last_qa=short, next_pending_node_id=unit_next[0],
             next_pending_node_title=unit_next[1], complete=len(uids)==48)
    u.setdefault("qa_by_node", {})[NODE] = short
    sub = u.setdefault("subunit_12a", {})
    sub.update(published_node_ids=sids, published_node_count=len(sids), planned_node_count=6,
               last_published_node_id=NODE, next_pending_node_id=sub_next[0], next_pending_node_title=sub_next[1],
               complete=len(sids)==6, last_qa=short, updated_at="2026-11-30", status=status)
    ensure(git("rev-parse", "HEAD").decode().strip()==head and not git("status", "--porcelain").strip(),
           "Checkout changed during validation.")
    new_checkpoint = json.dumps(p, ensure_ascii=False, separators=(",", ":")) + ("\n" if raw.endswith("\n") else "")
    Path(CHAPTER).write_bytes(chapter)
    Path(AUDIT).parent.mkdir(parents=True, exist_ok=True)
    Path(AUDIT).write_bytes(audit)
    Path("index.html").write_text(new_menu, encoding="utf-8")
    Path("sitemap.xml").write_text(new_sitemap, encoding="utf-8")
    Path(CHECKPOINT).write_text(new_checkpoint, encoding="utf-8")
    print(f"Prepared five files from {head}. Published count would be {len(ids)}. Review diff before atomic commit/push.")

if __name__ == "__main__":
    prepare()
