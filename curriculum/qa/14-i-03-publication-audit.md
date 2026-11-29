# 14.I.03 — Sampling Distributions, Estimation and Confidence Intervals

Internal audit, 2026-11-29. Initial main c3425c03448c5d061ff56a16f290b951e8d8cfde. Final chapter blob 9cdcf201143f27dffcfeeaef0b3eaf71c873fe28, chapter commit 0364dd918c9f9a0cb388a6d96e5a0c5dcf112ee3, isolated branch draft/14.I.03-sampling-estimation. Production deployment verification is separate.

## Syllabus coverage matrix
Revised merged CSIR–UGC–DBT January 2026 Unit 14.I and legacy CSIR–UGC NET Life Sciences Unit 13.D explicitly include sampling distributions and confidence intervals. Archived MP SET 2024 Life Sciences Unit 13.D is a comparator; current official MP SET version not independently established. Repository roadmap defines seven microtopics.

| Official concept | Roadmap microtopic | Section | Depth and experimental relevance | Examination verification |
|---|---|---|---|---|
| Sampling distributions | Population vs sample | population | Target/frame/unit, sampling designs, representativeness and replication | B/C design questions; covered |
| Sampling distributions | Sampling distributions | sampling | Enumerated sampling means, variance, finite population, covariance and weighting | B/C derivations; covered |
| Sampling distributions | CLT | clt | Classical assumptions, standardization, skew, discrete approximations and LLN distinction | B/C probability and limits; covered |
| Sampling distributions | Standard error | se | SD versus SE, paired and clustered variation, uncertainty components | B/C design calculations; covered |
| Confidence intervals | Confidence intervals | ci | z, t, proportion, variance, coverage, prediction distinctions and limitations | B/C interval reasoning; covered |
| Confidence intervals | Sample size | size | Precision, rounding, design inflation, attrition and limitations | B/C design planning; covered |
| Sampling distributions and confidence intervals | Estimation uncertainty | estimation; se; ci | Bias, consistency, MSE, variance estimation, missingness, interpretation | B/C comparison and bias; covered |

Molecular pathways, molecular structures and physiological regulatory mechanisms are not intrinsic to this mathematical statistics node; biological experimental settings and quantitative models provide the relevant applications. Formal advanced mathematical proofs and specialist inference are deliberately outside scope.

## Academic and saved-HTML review
Scientific pass: independently recomputed 48 numerical assertions; inspected the 52 answer keys and explanations; checked formulas, assumptions, independence, variance decomposition, confidence coverage and reference support. Corrected ambiguous and overly simple Part C questions. Reference entries include original Student paper and NIST/Penn State teaching resources. Official PDFs inspected visually; no external peer review claimed.

Editorial pass: independently examined sequence from foundational concepts through estimation, worked examples, interpretation, revision; revised figure labeling/spacing, added figure enlargement controls and recall answers, preserved established responsive reader and navigation resolution. Compared with existing Unit 14 neurophysiology reader. All examples and original practice are explicitly illustrative.

Read back final saved HTML: 13,496 teaching words across 107 teaching-prose paragraphs (whitespace token count after removing tags/entities); 19,065 visible article words excluding SVG markup; 10 original accessible SVGs (8 quantitative plots, including interval schematics, 2 conceptual diagrams); 3 tables; at least 12 distinct worked numerical examples (including finite-population variance, weighted estimation, CLT tail/central probabilities, binomial zero-event probability, Poisson variance, continuity correction, biological vs technical replication, paired variance, t interval, Wald interval coverage and sample-size planning); 52 original questions (24 B, 28 C, 0 other), 52 explanations, balanced keys; 15 misconceptions; 12 active recall prompts with answers; 14 reference entries. No duplicated teaching paragraphs or element IDs, unresolved internal anchors or placeholder text. SVG labels and zoom targets resolve; canonical and reader control IDs present. Static structure inspected, not external HTML5 validation.

| Rubric | Score | Evidence |
|---|---:|---|
| Scientific accuracy | 19/20 | 48 arithmetic checks, assumptions and answer-key inspection; no external expert review |
| Syllabus coverage | 15/15 | Matrix above, seven of seven |
| Genuine teaching depth | 15/15 | Saved prose count within range, no exact duplicate paragraphs |
| Pedagogy | 10/10 | Progressive explanations, derivations, biological examples and interpretation |
| Illustrations | 9/10 | Ten distinct labeled figures and zoom targets; no rendered-device inspection |
| Exam practice | 9/10 | 52 original explained questions, analytical C; not externally calibrated |
| Analytical reasoning | 5/5 | Sampling enumeration, covariance, coverage and design planning |
| Revision | 5/5 | Formula table, checklist, conceptual links, 12 recall answers |
| Reader/accessibility | 4/5 | Established reader architecture and static label checks; runtime/screen-reader not tested |
| Technical/SEO | 4/5 | Canonical, anchors and static HTML checks; formal validator and exhaustive external HTTP not run |
| Total | 95/100 | Internal academic gate passes; production integration/deployment are separate gates |

Limitations: no independent browser/mobile or assistive-technology runtime tests, formal external validator, or exhaustive live verification of every external reference; no independent human reviewer. Deployment and actual live verification must be reported independently after publishing.
