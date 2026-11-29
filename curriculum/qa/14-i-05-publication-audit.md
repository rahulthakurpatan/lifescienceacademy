# 14.I.05 — publication audit (2026-11-29)

Initial main: c3425c03448c5d061ff56a16f290b951e8d8cfde. Isolated chapter blob: 5f3e034182f60a0db3d1c525c890e95fb40e8913. No existing chapter at initial inspection. Working branch: develop/14-i-05-comparing-means-20261129.

## Syllabus coverage matrix

Authority: CSIR–UGC–DBT revised merged LS&BT syllabus dated January 2026, Unit 14.I (statistical methods); academy Unit 14.I roadmap. The separate legacy June 2026 syllabus and archived MP SET 2024 comparator do not explicitly list a statistical methods block; do not assert explicit coverage in those versions. Newer MPPSC official syllabus not independently located.

| Syllabus concept / roadmap microtopic | Teaching section | Depth and experimental/exam relevance | Checked |
|---|---|---|---|
| Statistical tests / one-sample t | student, one | distribution, SE, df, fixed biological reference, worked inference | yes |
| Statistical tests / paired t | paired, study-contrasts | within-unit differences, covariance, paired seedling example | yes |
| Statistical tests / independent pooled t | pooled, variance-derivation | sampling variances, pooling, independent units | yes |
| Statistical tests / Welch t | welch, variance-derivation | unequal variance, df, unequal sizes, numerical contrasts | yes |
| Nonparametric comparison / Mann–Whitney | mann, exact-rank-reasoning | U, ties, null, exact inference, ordering effect | yes |
| Nonparametric comparison / Wilcoxon | signed, location-estimation | paired differences, ranks, symmetry, zeros, sign test | yes |
| Assumptions and selection | design, assumptions, diagnostics-cases | measurement scales, independence, diagnostics, pseudoreplication | yes |
| Confidence intervals and effect interpretation | intervals, mean-shift-case, reporting-integrated | intervals, estimands, standardized effects, biological relevance | yes |

Molecular structure, biochemical pathways and regulation are not intrinsic dimensions of a mathematical inference method; biological experimental design, quantitative principles, application, historical development, evidence, limits and interpretation replace them here. All demonstration datasets explicitly illustrative.

## Saved HTML audit
- 13,838 teaching words (regex over stripped and entity-separated text of p.teaching-prose only; letters/numbers with internal apostrophe/hyphen); 13,841 whitespace tokens; 146 distinct teaching paragraphs; 19 teaching sections.
- 10 original SVGs, including eight plots and two design/rank illustrations. All have viewBox, title, desc and valid label references. Four responsive tables; at least 20 quantitative worked passages (one/paired/pooled/Welch examples, covariance, rank and sign enumeration, ties, effect and interval calculations, planning, allocation, multiplicity and integrated examples).
- 55 original questions (23 B, 32 C), 55 nonempty answer/reasoning blocks; 15 misconception checks and 12 recall prompts; mastery checklist and comparison table; 11 source entries.
- No duplicate IDs or teaching paragraphs; all internal anchors and aria-labelledby targets resolve; explicit HTML/SVG nesting balanced in lexical check excluding CSS/JS; no TODO/lorem ipsum/replacement characters. One H1, canonical matches intended GitHub Pages project URL. Four home links use ./; reader template preserved; adjacent links resolve dynamically from published index entries.
- Scientific review: independent SciPy calculations for illustrative t, df, CIs, exact rank/sign probabilities, sample-size approximations and effect measures. Examples: one sample t=2.828427, p=.0474207; paired t=6.324555; pooled t=2.309401; unequal n Welch t=1.838037, df=4.22462; exact U p=.2; signed-rank p=.125; sign p=.375. All question keys inspected, including ties, paired changes, exact enumeration and assumptions. Corrected a Welch interval precision and clarified nulls for rank-test items.
- Separate editorial review: reordered connected pedagogy, expanded misconceptions and practice, checked headings, accessible figures, theme-aware labels, captions, scrollable keyboard-accessible tables, reader controls, TOC and canonical. Re-read final saved blob after corrections.
- References checked against official syllabus documents, NIST, R stats documentation, Fay/Proschan and Lazic et al., Welch historical source. The 11 entries include syllabus comparators, not eleven research papers.

## Internal static quality rubric
Scientific accuracy 19/20; syllabus scope 15/15; teaching depth 15/15; pedagogy 9/10; illustrations 9/10; exam practice 10/10; analytical reasoning 5/5; revision 5/5; reader/accessibility 4/5; technical/SEO 4/5. Total 95/100. Deductions reflect remaining render/accessibility uncertainty and pedagogical limitations. Two internal reviews, not external peer review. Source-level QA only: no independent browser/mobile visual rendering or interactive keyboard/theme testing, no formal external HTML validator; direct Pages HTTP was unavailable from execution container. Production and deployment verification remain separate gates. No claim of live completion in this record.
