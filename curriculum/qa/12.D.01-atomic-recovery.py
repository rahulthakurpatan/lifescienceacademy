from pathlib import Path
import json,re,subprocess,hashlib,xml.etree.ElementTree as ET
def git(*a): return subprocess.check_output(['git',*a])
def sha(b): return hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()
n='12.D.01'
title='Microbial Growth and Industrial Culture Fundamentals'
page='microbial-growth-and-industrial-culture-fundamentals.html'
nextpage='microbial-growth-kinetics-and-substrate-utilisation.html'
root='https://rahulthakurpatan.github.io/lifescienceacademy/'
base=git('rev-parse','HEAD').decode().strip()
source='0fe71e6f4fbecdccd6a65604733a452c00e6bd2f'
audit='curriculum/qa/12.D.01-publication-audit.md'
road='curriculum/subunit-12d-bioprocess-engineering-technology-node-map.md'
unit='curriculum/unit-12-biochemical-engineering-industrial-biotechnology-subunit-map.md'
checkpoint=Path('curriculum/academy-progress.json')
j=json.loads(checkpoint.read_text())
index=Path('index.html')
sitemap=Path('sitemap.xml')
def rows(s): return re.findall(r'<li><span class="topic-code">([^<]+)</span><span><strong>([\s\S]*?)</strong>',s)
def linked(s): return {i:re.search(r'<a href="([^"]+)"',v).group(1) for i,v in rows(s) if '<a href="' in v}
def change(p,old,new):
    s=Path(p).read_text()
    assert s.count(old)==1,(p,old,s.count(old))
    Path(p).write_text(s.replace(old,new))
before=linked(index.read_text())
assert set(before)==set(j['published_node_ids']) and len(before)==j['published_node_count']
assert n not in before and not Path(page).exists() and n not in j['qa_history_by_node']
assert before['12.D.02']==nextpage
raw=git('show',source+':'+page)
assert sha(raw)=='f6dbf575f0face617e69fb0e23721c02357e4dec'
s=raw.decode()
if '12.C.06' in before:
    old='<span class="disabled-nav">12.C.06 — Glycolytic Oscillations and Biological Clocks</span>'
    assert s.count(old)==1
    s=s.replace(old,'<a href="'+before['12.C.06']+'">← 12.C.06 — Glycolytic Oscillations and Biological Clocks</a>')
    prev=Path(before['12.C.06'])
    a=prev.read_text()
    pattern=r'<span[^>]*class="disabled-nav"[^>]*>12\.D\.01 — '+re.escape(title)+r'</span>'
    a,k=re.subn(pattern,'<a href="'+page+'">12.D.01 — '+title+' →</a>',a)
    assert k==1
    prev.write_text(a)
Path(page).write_bytes(s.encode())
p=re.findall(r'<p class="teaching-prose">([\s\S]*?)</p>',s)
words=re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*",re.sub(r'<[^>]+>',' ',' '.join(p)))
assert len(words)==14665 and len(p)==len(set(p))==134,(len(words),len(p))
assert len(re.findall(r'<svg\b',s))==12 and len(re.findall(r'class="practice-question"',s))==55 and len(re.findall(r'class="answer-explanation"',s))==55
assert len(re.findall(r'class="misconception"',s))==20 and len(re.findall(r'id="recall-\d+"',s))==14
ids=re.findall(r'\bid="([^"]+)"',s)
assert len(ids)==len(set(ids)) and set(re.findall(r'href="#([^"]+)"',s))<=set(ids)
change(index,f'<li><span class="topic-code">{n}</span><span><strong>{title}</strong>',f'<li><span class="topic-code">{n}</span><span><strong><a href="{page}">{title}</a></strong>')
change(road,f'### {n} — {title}',f'### {n} — [{title}](../{page})')
change(unit,f'- {n} — **{title}:**',f'- {n} — **[{title}](../{page}):**')
change(nextpage,f'<span class="disabled-nav">{n} — {title}</span>',f'<a href="{page}">← {n} — {title}</a>')
assert root+page not in sitemap.read_text()
change(sitemap,'</urlset>',f'  <url><loc>{root+page}</loc><lastmod>2026-12-01</lastmod></url>\n</urlset>')
after=linked(index.read_text())
assert after==dict(before,**{n:page})
assert all(Path(x).is_file() for x in after.values())
locs=[el.text for el in ET.fromstring(sitemap.read_text()).iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert len(locs)==len(set(locs))==len(after)+1
assert set(locs)=={root}|{root+x for x in after.values()}
q=dict(node_id=n,title=title,chapter_path=page,chapter_blob_sha=sha(s.encode()),academic_source_blob_sha='2080e358f9ed0899455495c2965e6bee5a7774b7',working_branch='recovery/12-d-01-nav-checkpoint-01ad7803',working_commit_sha=source,audit_path=audit,publication_base_sha=base,review_date='2026-12-01',quality_score=95,academic_gate_passed=True,saved_html_audit_passed=True,teaching_words=14665,teaching_paragraphs=134,microtopics_covered=9,svg_count=12,graph_count=7,table_count=6,numerical_assertions_passed=34,questions_total=55,part_b_questions=25,part_c_questions=25,other_questions=5,answer_explanations=55,misconceptions=20,active_recall=14,reference_entries=16,status='published_deployment_verification_pending',review_provenance='Prior internal two-pass academic review retained; fresh saved-HTML counts and navigation audit. Browser and current official MP SET verification not performed.')
history=dict(j['qa_history_by_node'])
allrows=rows(index.read_text())
def pending(prefix=''):
    return next(((i,re.sub(r'<[^>]+>','',v)) for i,v in allrows if i.startswith(prefix) and i not in after),(None,None))
def refresh(d,prefix):
    m=[i for i,v in allrows if i.startswith(prefix) and i in after]
    d.update(published_node_ids=m,published_node_count=len(m),last_published_node_id=n,updated_at='2026-12-01',status=q['status'],previous_last_qa=d.get('last_qa'),last_qa=q)
    d['next_pending_node_id'],d['next_pending_node_title']=pending(prefix)
    d['complete']=d['next_pending_node_id'] is None
j['prior_publication_qa']=j.get('previous_last_qa')
j['previous_last_qa']=j.get('last_qa')
j.update(last_qa=q,node_id=n,title=title,unit='12',subunit='12.D',topic='Bioprocess Engineering and Technology',slug=page[:-5],url=root+page,main_baseline_sha=base,updated_at='2026-12-01',status=q['status'],published=True,publication_allowed=True,published_node_ids=[i for i,v in allrows if i in after],published_node_count=len(after),last_node_roadmap=road,curriculum_roadmap=unit,planned_node_count=48,planned_subunit_count=8,architecture_version='unit-12-biochemical-engineering-industrial-biotechnology-subunit-map')
j['next_pending_node_id'],j['next_pending_node_title']=pending()
j['qa_history_by_node'][n]=q
u=j['unit_12']
refresh(u,'12.')
u['qa_by_node'][n]=q
d=u['subunit_12d']
refresh(d,'12.D.')
j['unit12d_published_node_ids']=d['published_node_ids']
assert all(j['qa_history_by_node'][k]==v for k,v in history.items())
assert len(j['qa_history_by_node'])==len(history)+1
assert set(j['published_node_ids'])==set(after)
checkpoint.write_text(json.dumps(j,ensure_ascii=False,separators=(',',':'))+'\n')
audittext=git('show',source+':'+audit).decode()
Path(audit).write_text(audittext+f'\n## Atomic runner reconciliation — 2026-12-01\nBaseline {base}; final chapter blob {q["chapter_blob_sha"]}. Saved HTML rechecked: 14665 lexical teaching words, 134 unique paragraphs, 12 SVGs, 55 questions/answers, 20 misconceptions and 14 recall prompts, unique IDs and resolved anchors. Prior 95/100 internal review retained. Fresh menu, unit/subunit maps, reciprocal navigation, sitemap and full checkpoint reconciled; all prior QA history preserved. Candidate counts {len(after)}/723, unit {u["published_node_count"]}, subunit {d["published_node_count"]}. Production and public verification separate.\n')
print('PASS',base,q['chapter_blob_sha'],len(after),u['published_node_count'],d['published_node_count'],len(j['qa_history_by_node']))
