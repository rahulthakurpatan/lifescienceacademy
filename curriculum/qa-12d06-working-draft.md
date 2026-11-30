# Node 12.D.06 — isolated draft QA checkpoint

Publication hold. This document is an internal development record, not a declaration of production readiness.

- Initial and last inspected main: 258ec4a318e07dff38f2cc2f6fcf34bd65109301.
- Draft chapter commit: de016819c8874c9732fdbfe952c38a3e951c400e.
- Draft HTML blob: 2c9548e0214590a3fe43eb4d55504e2e51e7043f.
- File: oxygen-transfer-aeration-agitation-and-fluid-rheology.html.
- HTML intentionally carries noindex,nofollow pending publication review.
- Saved HTML re-read and audited: 14,201 whitespace-delimited tokens within p.teaching-prose only (14,218 using Unicode lexical word matching); 154 paragraphs; zero exact duplicate paragraphs; 10 SVGs and captions; 3 tables; 8 boxed worked examples; 50 question cards with 50 nonempty explanations (20 B, 20 C, 10 other); 15 misconception blocks; 12 recall items. Five plotted-axis graphs within SVGs (Henry, supply/demand intersection, transient, shear stress, apparent viscosity).
- No duplicate IDs, unresolved TOC fragments, missing aria-labelledby references, missing diagram zoom targets, duplicate question numbers or tested placeholder markers. Selected HTML tag counts balanced. This is a static structural audit, not a DOM parser or browser-rendering test.
- Comparison chapter metabolic-engineering-in-plants.html contained 13,533 whitespace-delimited teaching prose words under the same selector.

## Scope matrix

| Scope | Section IDs | Analytical relevance | State |
|---|---|---|---|
| Dissolved oxygen | oxygen-problem, equilibrium | Concentration versus rate; saturation reference; Henry convention | Present |
| Gas–liquid driving force | films, equilibrium | Diffusion; sign and dimensions; interfacial resistance | Present |
| OTR and OUR | balance, reasoning | Conservation and rate basis; illustrative balance | Present |
| Volumetric coefficient and measurement | films, measurement | Coefficient identifiability; transient; independent observations | Present |
| Oxygen limitation | limitation | Concentration-dependent demand; physiology and gradients | Present |
| Aeration | aeration | Gas holdup, area and gas composition | Present |
| Agitation, mixing and power | agitation | Reynolds and power numbers, tracer reasoning, shear | Present |
| Rheology | rheology | Constitutive equations and stress-rate graphs | Present |

Official merged syllabus (21 Jan 2026), printed page 13, visually checked. Unit 12 and subunit 12.D maps read. Legacy SET applicability is a supporting applied-biology connection, not a standalone engineering unit; current official MP SET document not independently obtained in this run. Six reference destinations identified from authoritative source results (CSIR, Elsevier, ACS, IUPAC and a journal review); this is not a full-text reference-by-reference claim audit.

## Review and remaining gate

Scientific review pass in progress: dimensional and sign checks of transport, amount balances, steady-state and transient expressions, shear models, and sample numerical calculations; no independent systematic verification of every question and distractor completed. Editorial review pass in progress: checked sequence and headings, saved prose count, exact duplicates, navigation structure and preserved reader shell; browser rendering, dark theme, mobile layout and actual interaction tests not performed. Some practice distractors require deeper revision. No final P15 score awarded; 95/100 is not established.

Production main still lacks target and next node at inferred root paths; target and 12.D.07 are unlinked in inspected index. Main sitemap does not include the target. Progress JSON returned an empty string on repeated reads, so quality holds and counter reconciliation cannot be established. Live target URL attempted; tool reported inaccessible, not a verified HTTP status. No production changes or deployment attempted.

Status: COMMITTED TO WORKING BRANCH. Do not merge until remaining scientific/editorial reviews, question validation, visual checks, current SET evidence, progress checkpoint reconciliation and publication gate are complete. Remove draft noindex only in validated atomic production change.


## Recovery audit — 2026-11-30, subsequent session

- Re-inspected main at 64c2c0aaa5d8c7dd6853a09ca9c2a9b917b6dcb2 and existing target branch. Initial comparison: draft five commits ahead, two behind main; target absent from main tree and unlinked in index.
- Reused original chapter, with no changes to teaching prose or production files. Revised 18 Part C questions for explicit conditions, data interpretation, quantitative or multistep reasoning and distractor explanations; expanded all 20 Part B explanations. Rechecked remaining two Part C calculations (stress/viscosity ratios and geometric decline) and read ten other answers. Examples are illustrative, not experimental claims. Commits: b75dfec7e38a79121d8a24d9b8f901b53d7a7858 and 126b82b377b22d1846308a4520390dd62edbb942. Final chapter blob: 25069a1c97e744fade10c80aab6f799a52912175.
- Post-edit saved-file static audit: 14,201 whitespace-delimited teaching-prose words in 154 paragraphs, zero exact duplicate teaching paragraphs, 10 SVGs and 10 captions, 3 tables, 8 worked-example blocks, 50 questions (20 B / 20 C / 10 other), 50 nonempty explanations, 12 recall items, 15 misconception headings, six reference entries. No duplicate IDs, unresolved fragment links, missing aria-labelledby or zoom targets in the static scan. No final visual/browser checks.
- Independently inspected official revised syllabus printed page 13 and December 2026 implementation notice; Doran's second-edition publisher record and oxygen-transfer review search results checked. Direct ACS and IUPAC fetches returned 403; current official MP SET document not independently verified. These checks are not a complete scientific or editorial review.
- Progress checkpoint is 3,946,587 bytes in the tree; file fetch returns empty content and direct raw connector fetch reports HTTP 400 (too large or unsupported). Cannot safely reconcile quality_hold or progress counts. Latest checked main unchanged; Pages deployment for that existing main succeeded, not for target draft. Target live URL could not be accessed by web tool, no HTTP status verified.
- No P15 numerical score assigned. Production publication remains blocked by full academic and editorial review, visual testing, references/SET verification and checkpoint reconciliation. Preserve noindex and leave production untouched.
- Status: COMMITTED TO WORKING BRANCH.
