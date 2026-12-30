# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## B1. Amendment timeline (provenance facts from git; post hoc)

First held-out inference: **2026-12-21T23:12:50** (server local time, EST, UTC−5), the earliest `started` field among `full/runs/*/test*.meta.json` (`/home/manikm/ANCHOR_v2.2/full/runs/gpt-oss-120b/test.direct.r0.meta.json`); the matching vLLM log `full/logs/test.gpt-oss-120b.rep0.log` begins at 12-21 23:12:01 (engine start).

Commit = first commit on the history of `v2.3-final-freeze` whose changes to CHANGELOG_v2.2.md, CHANGELOG_v2.3.md or PROTOCOL_v2.3.md add the id. Freeze entered = first freeze tag containing that commit (v2.2-pilot2-freeze → 4fa9e3b, v2.2.1-pilot2-freeze → 9971c0b, v2.3-final-freeze → 2beb56f).

| id | description | commit | commit time | freeze entered | before first held-out inference |
|---|---|---|---|---|---|
| A1 | New scope PRIOR_TO_EPISODE for `prior_vte` in PERC and Wells; v2.1 EVER reading kept as sensitivity registry `RULES_EVER` and `gold_sens_ever` | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A2 | Extraction prompt: (i) value formats for composite variables and "never split them"; (ii) never create a timepoint for an undated value, every timepoint needs n | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A3 | Gate G4 = semantic strict attribution (accepts only declared assumption A-undated; age/sex timepoint-irrelevant); all gates count every expected case (invalid = | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A4 | Hypotheses restructured: H1a/H1b ANCHOR vs B0 (set-capable); H2 vs B2; new H2b vs B0; H3 non-inferiority on identical B1-applicable subset; H5 B5 ablation; T1 0 | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A5 | B1 not applicable to task *all*: no point call, rows `applicable=0`, excluded; all B1 comparisons on identical applicable subsets. | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A6 | New baseline B5 (LLM executor): same model receives exactly the parsed, verified Evidence ANCHOR executes on (serialized), the same criteria text, the time sema | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A7 | Model configurations: Qwen4 low + none, gpt-oss medium, Glimmer 1.5 low, Gemma 4 at TP=2 / 32k | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A8 | Unit normalization: urea mmol/L (×2.8), °F, creatinine and bilirubin µmol/L; the claimed unit must agree with the quote; unknown units rejected. | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A9 | Missing-value profile `medcalc` (unstated cough = absent) and SOFA MedCalc-boundary registry — external sensitivity only; boundary flags reported. | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A10 | F4 hard renderer (alternative units, abbreviations, relative clock-time phrases, reversed chronology, grouped negations, family-history and lab distractors, fil | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A11 | Pilot 2: 18 dev families never used in Pilot 1 (3 per score) + 6 dev_hard families = 24 families, 184 cases; 3 repeats. | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A12 | Repeats are repeated measurements: per-case means before any gate or CI; run-to-run agreement reported | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A13 | MedCalc-Bench train and test cases live in separate files; the scorer refuses mixed files; train is prevalence-only unless label provenance is confirmed. | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A14 | Freeze: `scripts/freeze.py` hashes code, prompts, gates, analysis, model registry, protocol and data; `run_vllm.py` refuses to run on any mismatch. | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A15 | Deviation ids renamed DV1–DV4 (collided with decisions D1–D5); oracle B1 described as a first-mention heuristic (real LLM point extraction does better). | 4fa9e3b | 2026-12-21T08:40:00-05:00 | v2.2-pilot2-freeze | yes |
| A16 | G4 defect fixed | a593e86 | 2026-12-21T13:26:44-05:00 | v2.2.1-pilot2-freeze | yes |
| A17 | B0 receives the same rule information as B5 | a593e86 | 2026-12-21T13:26:44-05:00 | v2.2.1-pilot2-freeze | yes |
| A18 | Complete coverage before gates; raw outputs preserved | a593e86 | 2026-12-21T13:26:44-05:00 | v2.2.1-pilot2-freeze | yes |
| A19 | VTE extraction independent of D1 | a593e86 | 2026-12-21T13:26:44-05:00 | v2.2.1-pilot2-freeze | yes |
| A20 | Rare-event intervals reviewed | a593e86 | 2026-12-21T13:26:44-05:00 | v2.2.1-pilot2-freeze | yes |
| A21 | B1 Pilot-2 count corrected to 140 applicable cases (184 − 44 task-*all*); the brief said 138. | a593e86 | 2026-12-21T13:26:44-05:00 | v2.2.1-pilot2-freeze | yes |
| A22 | M5 defect fixed | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |
| A23 | Rare-event procedure finalized | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |
| A24 | Hardened secondary variant ANCHOR-H (H-1 SOFA rejections propagate uncertainty; H-2 variable-specific quote support and negation scope; H-3 conventional scoring | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |
| A25 | Matched evidence verified | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |
| A26 | Newly diagnosed conditions = documented limitation | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |
| A27 | Final freeze with investigator approval | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |
| A28 | CPU analysis dependencies pinned: numpy 2.3.5, PyYAML 6.0.5, scipy 1.18.1 (Python 3.12), i.e | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |
| A29 | Repeat sensitivity | fb251d4 | 2026-12-21T22:11:34-05:00 | v2.3-final-freeze | yes |

**Public registry.** The protocol was frozen and hashed locally but was not deposited in a public registry before held-out inference. The only textual hit is the research-plan builder `docs/build_plan_pdf.py` line 95 ("a pre-registered pilot"), plan wording with no registry identifier, URL or deposit record; it is not evidence of a public registration. AUTHOR TO CONFIRM that no registration exists outside the archive.

Hashes prove content identity, not timing; commit timestamps are author-controlled (set by the committing machine).

**Deposit package (prepared, not uploaded):** `deposit/anchor_revision_deposit.zip`, sha256 `a6b5aeb7f8836dc7d10eb02ea6b2e42ca385ea539822b8fc0931987de016cf8a`, 62 files; excluded-content check: PASS.


## Addendum 2026-12-28 (author request): reasons for A22–A29 and test-split check

Requested in the author's Phase C approval. The rows above are unchanged. Full table: `B1_A22_A29.csv`.

| id | reason (one line) |
|---|---|
| A22 | Fix a v2.2.1 defect: gate M5 was computed after collapsing repeats (0.952 instead of 1.000). |
| A23 | Remove the invalid upper(A) − estimate(B) comparison and make the Holm family size independent of the data. |
| A24 | Add the secondary variant ANCHOR-H for Pilot 2 failure mechanisms. It is post hoc and changes no primary code path. |
| A25 | Give B5 the same hardened evidence as ANCHOR-H, so the comparison is matched and hash-verified. |
| A26 | Declare in-episode onset a documented limitation, with a descriptive stratum and a sensitivity analysis (no prompt or gold change). |
| A27 | Require investigator approval of the final freeze before any held-out GPU run. |
| A28 | Pin the CPU analysis dependencies and check them at start. |
| A29 | Add repeats 1–2 for the two configurations with the lowest Pilot 2 repeat agreement (0.935, 0.946); repeat 0 stays primary. |

**Test-split check: no amendment used test-split information, as far as the archive can show.**
- A22–A29 were committed in fb251d4 at 2026-12-21T22:11:34-05:00. The first held-out inference started at 2026-12-21T23:12:50, so no test, hard or stress model output existed when they were written.
- fb251d4 changes no test-split file. No `results/full` or other test-derived result exists in git history up to fb251d4.
- Every evidence basis in CHANGELOG_v2.3.md is Pilot 2 outputs, dev or dev_hard gold, or simulation. The changelog states "no held-out note was opened, no test case was generated".
- The test notes themselves (data/test*.jsonl, committed 2026-12-21 08:24–08:38) were on disk at the time. The archive cannot prove that no person read them. That rests on the changelog statement and needs the author's confirmation.

**Author confirmation (2026-12-28):** the author confirms in writing that no held-out note (test, hard or stress
split) was opened before the first held-out run at 2026-12-21 23:12. Recorded at the author's request in reply to
the Phase C pre-launch report.

**Author confirmation (2026-12-28), registration:** the author confirmed in writing that no public protocol registration exists (this answers the AUTHOR TO CONFIRM note in the Public registry paragraph above, which is kept unchanged).
