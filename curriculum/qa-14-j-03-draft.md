# 14.J.03 — Animal Ethics and Responsible Biomedical Research — draft QA record

Date: 2026-11-29. **Working branch only; production publication blocked.**
Chapter: `animal-ethics-and-responsible-biomedical-research.html`.
Chapter commit: `adc4085d298608ad8cea7f3f5e7512dfe243b86d`.
Verified chapter blob: `fd8ed9a68e4ca9d4948157c8c226658964dd7876`.
Initial main: `c3425c03448c5d061ff56a16f290b951e8d8cfde`.
Latest inspected main: `ff9cf232288fef81044a7bc79e5cffffd3659978`.
Do not merge this branch wholesale or activate the chapter until the outstanding gate checks and production reconciliation are completed. Keep noindex,nofollow until final production validation.

## Scope and coverage matrix

The revised CSIR–UGC–DBT Life Sciences and Biotechnology syllabus (21 January 2026, printed p. 16, Unit 14.J) explicitly covers animal ethics and research ethics. The separate legacy NET Life Sciences syllabus (29 January 2026) and archived MP SET 2024 Life Sciences Paper II list methods in their Unit 13 but do not separately list the revised 14.J ethics subunit on the inspected methods pages. Treat alignment to the latter as methodological context, not a claim of an explicit standalone ethics requirement or current MP SET exam guarantee. The Academy subunit roadmap is the authority for the nine instructional microtopics.

| Required Academy microtopic | Saved HTML section IDs | Depth and evidence | Exam relevance | Draft coverage |
|---|---|---|---|---|
| 3Rs | replacement, controls-alternatives, reduction, welfare, evidence-models | Domain-specific alternatives, independent units, model validation, bias and welfare | Distinguish R categories and justify alternatives | Present |
| Animal welfare | welfare, welfare-assessment | HPA axis, species-specific context, Five Domains, limitations of isolated markers | Physiological inference, welfare versus measurement | Present |
| Ethical review | review, independent-review, risk-review, evidence-review | Independent justification, alternatives, risk, conflicts and amendments | Prospective review versus reporting | Present |
| Humane endpoints | endpoints, endpoint-reasoning | Protective criteria, scientific endpoints, missingness, surrogate outcomes | Withdrawal and refinement reasoning | Present |
| CCSEA and IAEC | review, independent-review | Indian framework, national/institutional responsibilities, historical CPCSEA terminology | Distinguish IAEC, CCSEA and ARRIVE | Present |
| Informed consent | consent, consent-elements | Understanding, voluntariness, documentation, changes and waiver context | Signature versus process, risk communication | Present |
| Human research ethics | human, ethical-history, human-design | Principles, history, risk/benefit, equipoise, comparators and study design | Ethical scenario interpretation | Present |
| Vulnerable participants | vulnerability, vulnerability-contexts | Dependency, child assent, capacity, fair inclusion and community context | Context-specific safeguards | Present |
| Privacy | privacy, information-lifecycle, data-inference | Linkage, confidentiality, secondary use, aggregation, attrition | Identify information risks and limits | Present |

Mechanistic molecular detail is included only where it supports welfare or model validity. No invasive procedures, euthanasia protocols, medication directions, laboratory recipes or unsupported legal thresholds. Regulatory governance is a conceptual subject; not every dimension of molecular structure or kinetics is applicable. Illustrative datasets are explicitly hypothetical.

## Academic review (internal, not external peer review)

Reviewed source framework against the NC3Rs 3Rs and humane endpoints, ARRIVE 2.0 experimental unit/sample size/randomisation/blinding, the CCSEA official acts/rules/guidelines portal, ICMR 2017 guidelines listing and later addenda, WMA Helsinki 2024, Belmont, Five Domains 2020, and National Academies historical evidence. Revised the chapter to distinguish general guidance from jurisdiction-specific permission. Corrected model and welfare distinctions, audited all 50 answer keys and preserved correct option text through rotation. Checked illustrative arithmetic (8/sqrt(16)=2, 8/sqrt(64)=1; 36/40=90%, 24/40=60%; 60/80=75%; mean of 2,4,6,8 is 5; remaining 2,4 mean is 3; 20/50=40%, 10/50=20%). Not a full regulatory compliance opinion or independent scientific peer review. Source-by-source claim traceability and full legal document verification remain incomplete.

## Editorial/student experience review (internal)

Used the existing Unit 14.C.03 reader template (exemplar 14,078 teaching words on initial inspection). Replaced node identifiers, title, metadata, TOC, article, dynamic adjacent-node identifiers and references. Reviewed sequence from principles through design, animal welfare, governance, human ethics, consent, vulnerability, privacy and synthesis. Expanded all 15 misconception explanations, strengthened revision and added explanations of incorrect alternatives to all 50 questions. Moved three analytical figures into their associated sections. Text and SVG use theme variables; template provides reading preferences, progress, focus, dynamic menu-derived navigation and dialog. No published adjacent chapter links are hardcoded. No browser rendering or keyboard interaction testing could be performed. Some figures remain conceptual flow diagrams rather than experimentally measured plots.

## Final saved-HTML inspection

Counted words only from the contents of p.teaching-prose elements (stripped tags; whitespace-delimited); excluded headings, UI, diagrams, tables, practice, misconceptions, references and revision. Fresh branch fetch verified:

- Teaching words: 13,856; 191 prose paragraphs; no exact duplicate teaching paragraphs.
- 30 anchored sections; 1 H1; no unresolved fragment anchors or duplicate IDs detected.
- SVGs: 10 with title, description and aria-labelledby; 2 illustrative quantitative graphs; 2 tables.
- Questions: 50 (20 Part B, 21 Part C, 9 SET), 4 choices and answer/explanation per question. Answer positions A=13, B=13, C=12, D=12. Correct answer mapping preserved when balancing choices.
- 15 misconception entries; 10 active recall prompts; mastery checklist, comparison table, terminology and quantitative checkpoints.
- 15 reference links to sources returned during research. Reference destination access not exhaustively retested after save.
- Node ID 14.J.03 and canonical match intended production URL; no previous exemplar node identifiers detected.
- noindex,nofollow retained deliberately on this non-production draft.
- No TODO, TBD, coming-soon, under-development or replacement-character markers detected by scan.
- Closing HTML tag present; inline reader architecture reused. Full DOM parser validation, rendering, mobile layout, keyboard, external link health, live assets and production navigation not verified.

## Quality rubric (provisional, evidence-limited)

| Category | Score | Reason |
|---|---:|---|
| Scientific accuracy | 18/20 | Sources and arithmetic checked; exhaustive claim traceability/regulatory verification incomplete |
| Syllabus and microtopics | 15/15 | All nine roadmap topics represented, version distinction recorded |
| Teaching depth | 15/15 | Verified 13,856 words within required range; substantial narrative sections |
| Pedagogical quality | 9/10 | Progressive narrative, scenarios and comparisons; no independent learner test |
| Illustrations | 8/10 | Ten accessible SVGs, two plots; visual rendering not verified |
| Questions and answers | 9/10 | Fifty reviewed keys, explanations and analysis; no independent examiner validation |
| Experimental and analytical reasoning | 5/5 | Multiple hypothetical calculations, model/design and governance scenarios |
| Revision and mastery | 5/5 | Terminology, comparisons, recall and checklist |
| Reader architecture and accessibility | 4/5 | Template preserved and static structure checked; runtime interactions untested |
| Technical integrity and SEO | 3/5 | Static checks pass; draft noindex, full parser/production integration and live checks incomplete |
| Total | 91/100 | Below 95 publication gate; not approved |

## Production/concurrency blockers

Main advanced during development. Latest inspected index contains 583 linked curriculum nodes; target remains unlinked and chapter missing from main. Latest inspected sitemap had 584 URL entries and no target entry. The progress checkpoint returned an empty string in UTF-8, line-limited and base64 fetches despite a blob SHA changing across main snapshots. Raw web access returned DisabledError; direct runtime network access failed DNS resolution. Cannot inspect quality_hold, current counters or reconcile checkpoint safely. Two conventional workflow paths returned 404; this does not establish Pages configuration. Web attempts at home, target and sitemap could not fetch content; no live HTTP status was verified.

No changes made to main, shared menus, sitemap, progress metadata, counters or another developer's work. No deployment was initiated. Before release, resolve checkpoint access, complete missing QA, re-read latest main and concurrent target status, prepare narrow semantic integration, remove draft noindex only after gate approval, publish atomically and verify actual deployed content. Next curriculum node 14.J.04 remains unlinked in latest inspected menu; 14.J.01 and 14.J.02 are also unlinked.

**Status: COMMITTED TO WORKING BRANCH — publication quality gate not passed.**