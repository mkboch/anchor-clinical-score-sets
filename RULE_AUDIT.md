# Rule audit (v2.2; source-review status updated in v2.3, §E)

> v2.2 note: deviation ids were renamed D1–D4 → **DV1–DV4** so they no longer collide with the
> pilot-review decisions D1–D5. Amendment A1 (below) changes the time scope of `prior_vte` in PERC
> and Wells PE. The v2.1 audit is archived unchanged at `archive/v2.1/RULE_AUDIT_v2.1.md`.

## Amendment A1 — "prior PE or DVT" and the current episode (post-pilot, 2026-12-21)

**Decision.** For PERC and Wells PE, `prior_vte` uses the new scope PRIOR_TO_EPISODE: at a
current-episode timepoint only an event *before the current episode began* counts; a VTE diagnosed
during the current episode does not. CHA2DS2-VASc keeps EVER_BEFORE (a stroke during the admission
counts afterwards).

**Source check (2026-12-21).** Every source found words the item as past history: Wells
"Previous objectively diagnosed DVT or PE" (AAFP 2004 Table 1), "Previous, objectively diagnosed DVT
or PE" (F1000Research 2020 Table 3a), "Previous DVT or PE" / "History of VTE" (several reviews);
PERC "Prior History of DVT/PE" (Guideline Central, citing Kline 2004) and "No prior PE or DVT"
(UMEM). In the PERC validation, emergency physicians recorded each factor with their suspicion of
PE *before any testing* (AFP Journal Club 2013). **No source explicitly addresses a VTE diagnosed
during the current episode.** A1 is therefore an **operational assumption**, grounded in the
"previous/prior/history" wording and in the rules' intended use at the initial assessment.

**Sensitivity analysis (pre-specified).** The v2.1 reading (EVER_BEFORE) is kept as registry
`RULES_EVER`; every case stores `gold_sens_ever`; scoring reports `ANCHOR@ever` against it. Effect on
gold: dev 27/920 cases (PERC 15, Wells 12), test 57/2,760, stress 49/780, pilot-1 3/138 (PERC#0006).
Scoring PERC or Wells at a later in-hospital timepoint is a temporal-reasoning test, not a
recommended clinical use of these pre-test tools; the paper says so.


Status: specification checked against MDCalc's calculator pages (fetched 2026-12-20). The original
derivation papers are cited but were **not** re-read in full text in this round. MedCalc-Bench
Verified's own implementations could not be fetched from here (GitHub folder listing blocked);
comparing against them is a server-side step (checklist at the end). Agreement between our two
implementations shows correctness relative to this specification only, not clinical validity.

Boundary tests for every threshold below are in `tests/test_core.py`
(`test_published_boundaries`, `test_sofa_urine_output_and_mcisaac_scope`) plus exhaustive
region-representative and 5,000-sample random cross-checks per score.

## CURB-65 — Lim et al., Thorax 2003;58:377-382
| Input | Criterion (points) | Unit | Time scope | Missing |
|---|---|---|---|---|
| confusion | new confusion (+1) | – | INDEX | unknown (normal = absent in benchmark mode) |
| bun | BUN > 19 mg/dL ≡ urea > 7 mmol/L (+1) | mg/dL; mmol/L rejected by parser | INDEX | unknown |
| resp_rate | ≥ 30/min (+1) | /min | INDEX | unknown |
| bp | SBP < 90 or DBP ≤ 60 mmHg (+1) | mmHg | INDEX | unknown |
| age | ≥ 65 (+1) | years | AS_OF | unknown |
Bands: 0–1 low, 2 moderate, 3–5 high (Lim 2003). MDCalc groups ≥ 2 as "moderate to high"; category
metrics use Lim's three groups. Convention timepoint: presentation (our choice; MDCalc states none).
Deviations: none known.

## PERC — Kline et al., J Thromb Haemost 2004;2:1247-1255
| Input | Criterion | Time scope | Notes |
|---|---|---|---|
| age | ≥ 50 | AS_OF | |
| hr | ≥ 100 /min | INDEX | note: Wells uses > 100 (tested) |
| spo2 | < 95% on room air | INDEX | |
| leg_swelling | unilateral leg swelling | INDEX | |
| hemoptysis | hemoptysis | INDEX | |
| recent_surgery_trauma | surgery or trauma ≤ 4 weeks ago requiring general anesthesia | LOOKBACK 4 weeks | extraction records the event and its timing; the executor applies the window |
| prior_vte | prior PE or DVT | EVER_BEFORE | |
| hormone_use | oral contraceptives, hormone replacement or estrogenic hormones | ACTIVE_AT | |
Output: count 0–8; PERC negative = 0. Deviations: none known.

## Wells criteria for PE — Wells et al., Thromb Haemost 2000;83:416-420
| Input | Criterion (points) | Time scope | Notes |
|---|---|---|---|
| dvt_signs | clinical signs/symptoms of DVT (3) | INDEX | |
| pe_most_likely | PE is #1 diagnosis or equally likely (3) | INDEX | wording corrected in v2.1 |
| hr | > 100 /min (1.5) | INDEX | |
| immobilization_surgery | immobilization ≥ 3 days or surgery in previous 4 weeks (1.5) | LOOKBACK 4 weeks | |
| prior_vte | previous objectively diagnosed PE or DVT (1.5) | EVER_BEFORE | |
| hemoptysis | (1) | INDEX | |
| malignancy | malignancy with treatment within 6 months or palliative (1) | ACTIVE_AT | **approximation**: modelled as a status rather than a 6-month treatment lookback |
Stored in half-point units. Bands: three-tier < 2 low, 2–6 moderate, > 6 high (two-tier ≤ 4 / > 4
available but unused). Deviation DV1: malignancy approximation above.

## CHA2DS2-VASc — Lip et al., Chest 2010;137:263-272
CHF (1), hypertension (1), age ≥ 75 (2) / 65–74 (1), diabetes (1), stroke/TIA/thromboembolism (2),
vascular disease = prior MI, PAD or aortic plaque (1), female (1). All history inputs EVER_BEFORE;
age and sex AS_OF. Scope: non-valvular AF (eligibility not modelled; assumed). Convention timepoint:
admission (our choice). Deviation DV2: eligibility (valvular AF) not checked.

## McIsaac (modified Centor) — McIsaac et al., CMAJ 1998;158:75-83
Temperature > 38 °C (1); cough absent (1); tender/swollen anterior cervical nodes (1); tonsillar
swelling or exudate (1); age 3–14 (+1), 15–44 (0), ≥ 45 (−1). Age < 3: no points defined → the rule
raises "not applicable" (v2.1). °F temperatures are rejected by the parser. Scope: recent-onset (≤ 3
days) acute pharyngitis — eligibility not modelled (DV3). Bands ≤ 1, 2–3, ≥ 4 follow the original
management groups; verify against the paper in Stage 0.

## SOFA — Vincent et al., Intensive Care Med 1996;22:707-710
Most abnormal value per organ over 24 h (WINDOW 24 h from the scoring timepoint).
| Organ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| PaO2/FiO2 | < 400 | < 300 | < 200 with respiratory support | < 100 with respiratory support |
| Platelets ×10³/µL | < 150 | < 100 | < 50 | < 20 |
| Bilirubin mg/dL | 1.2–1.9 | 2.0–5.9 | 6.0–11.9 | ≥ 12 |
| Cardiovascular | MAP < 70 | dopamine ≤ 5 or dobutamine | dopamine > 5 or epi/norepi ≤ 0.1 | dopamine > 15 or epi/norepi > 0.1 |
| GCS | 13–14 | 10–12 | 6–9 | < 6 |
| Renal | creatinine 1.2–1.9 | 2.0–3.4 | 3.5–4.9 or urine output < 500 mL/day | ≥ 5.0 or urine output < 200 mL/day |
v2.1 adds urine output (previously omitted): renal = worst over creatinine and 24-h urine output
observations. Declared assumptions: documented values are complete for the window ("window
completeness"); GCS taken as documented (MDCalc advises estimating off sedation; not modelled, DV4);
MDCalc counts CPAP as mechanical ventilation — the extraction prompt treats CPAP as support.
Optional real-data check: `scripts/mimic_structured.py validate` compares this implementation with
MIT-LCP mimic-code `first_day_sofa` on MIMIC-IV (credentialed access only).

## Deviations ledger
| Id | Score | Deviation | Handling |
|---|---|---|---|
| (A1) | PERC, Wells PE | prior_vte = before the current episode (operational assumption) | sensitivity analysis with the EVER reading |
| DV1 | Wells PE | malignancy as ACTIVE_AT status, not a 6-month treatment lookback | disclosed; sensitivity: exclude Wells from pooled results |
| DV2 | CHA2DS2-VASc | valvular-AF eligibility not checked | disclosed; synthetic patients assumed eligible |
| DV3 | McIsaac | ≤ 3-day onset eligibility not checked | disclosed |
| DV4 | SOFA | GCS "off sedation" estimate not modelled; window completeness assumed | disclosed |

## Stage 0 audit results (2026-12-21, axis2)

### A. Comparison with MedCalc-Bench Verified implementations
Source: github.com/nikhilk7153/MedCalc-Bench-Verified @ 801592132bfd833f049b517a4e013e00a5fc40fa
(2026-09-08), `calculator_implementations/{curb_65,perc_rule,wells_criteria_pe,cha2ds2_vasc_score,centor_score,sofa}.py`.

| Score | Thresholds | Missing-input convention | Differences |
|---|---|---|---|
| CURB-65 | identical (BUN > 19 mg/dL; RR ≥ 30; SBP < 90 or DBP ≤ 60; age ≥ 65) | confusion absent if unstated | MedCalc converts BUN units (mmol/L urea → mg/dL); our parser rejects mmol/L quotes (E1) |
| PERC | identical (age ≥ 50; HR ≥ 100; SaO2 < 95) | booleans absent if unstated | none |
| Wells PE | identical (HR > 100; items/points identical) | booleans absent if unstated | none |
| CHA2DS2-VASc | identical (age bands, female +1, stroke/TIA/TE +2, vascular = MI/PAD/aortic plaque) | history absent if unstated | none |
| McIsaac/Centor | identical cut-points (temp > 38 °C; age 3–14 +1, 15–44 0, ≥ 45 −1) | **unstated cough → +1 ("cough absent")** | E2 (missing cough), E3 (°F converted), E4 (age < 3 and non-integer ages) |
| SOFA | identical except two boundaries | GCS 15, no ventilation, no vasopressors if unstated | E5 (creatinine = 5.0), E6 (P/F in [199, 200) ventilated) |

Discrepancy ledger (external benchmark compatibility; none is an error in our registry):
| Id | Item | MedCalc-Bench Verified | ANCHOR registry | Handling |
|---|---|---|---|---|
| E1 | BUN/urea units | converts mmol/L | quote with mmol rejected (dropped as wrong unit) | affects external set only; report drops; possible later fix = convert urea mmol/L ×2.8 (needs approval) |
| E2 | McIsaac cough undocumented | +1 (treated as cough absent) | missing=normal mode: cough present (0) | external `@normal` accuracy will disagree on these notes; report as a convention difference; optional `medcalc` missing-policy proposed |
| E3 | temperature °F | converted to °C | °F quotes rejected | as E1 |
| E4 | McIsaac age < 3 | 0 age points | rule not applicable → invalid | negligible (study population was 3–76 y per abstract) |
| E5 | SOFA creatinine exactly 5.0 mg/dL | 3 points (`3.5 <= cr <= 5.0`) | 4 points (≥ 5.0, as MDCalc "≥5.0 (>440)") | primary table not accessible (see C); keep MDCalc; boundary disclosed |
| E6 | SOFA P/F ratio in [199, 200) with ventilation | 0 points (`100 <= ratio < 199` gap: implementation bug) | 3 points ("<200 with respiratory support") | keep ours; disclosed |

Synthetic gold is unaffected by E1–E6 (synthetic notes use mg/dL, °C, integer ages ≥ 5, and the
generator's creatinine draw can hit 5.0, where we follow MDCalc).

### B. Calculator names (external set)
`datasets/test_data.csv` names: "CURB-65 Score for Pneumonia Severity", "PERC Rule for Pulmonary Embolism",
"Wells' Criteria for Pulmonary Embolism", "CHA2DS2-VASc Score for Atrial Fibrillation Stroke Risk",
"Centor Score (Modified/McIsaac) for Strep Pharyngitis", "Sequential Organ Failure Assessment (SOFA) Score".
All six `NAME_MAP` substrings match exactly one name; "Wells' Criteria for DVT" is correctly excluded.
Overlap: 20 test cases per score (120) and 1,273 train cases.

### C. Derivation papers — access status (honest limits)
Full text of **none** of the six papers could be read from this environment (publisher paywalls / bot
walls; PMC pages for Lim 2003 and McIsaac 1998 served abstracts only). What could be checked:
| Paper | Accessed | Confirmed from source | Not verifiable here |
|---|---|---|---|
| Lim 2003 | abstract (PMC) | urea > 7 mmol/L; RR ≥ 30; SBP < 90 or DBP ≤ 60; age ≥ 65; "information available at initial hospital assessment" | confusion definition; 0–1/2/3–5 band labels |
| Kline 2004 | abstract (Europe PMC) | age < 50, pulse < 100, SaO2 > 94%, unilateral leg swelling, hemoptysis, recent trauma or surgery, prior PE/DVT, hormone use | room-air qualifier; 4-week / general-anesthesia wording; hormone definition |
| Wells 2000 | abstract (Europe PMC) | all 7 items and points; bands < 2 / 2–6 / > 6 and ≤ 4 / > 4 | "≥ 3 days" immobilization; malignancy definition; item 2 is worded "no alternative diagnosis" in the abstract |
| Lip 2010 | abstract (Europe PMC) | acronym and AF cohort only | all item definitions and points |
| McIsaac 1998 | abstract (PMC) | population aged 3–76 with new URTI; score range 0–4 | all criteria, age points, management groups |
| Vincent 1996 | metadata only | — | whole table, incl. > 5.0 vs ≥ 5.0 |
Secondary source re-read in full: MDCalc SOFA page (2026-12-21): creatinine "3.5–4.9 (300-440) or UOP <500"
= 3, "≥5.0 (>440) or UOP <200" = 4; bilirubin "≥12.0 (>204)" = 4; "most abnormal value … over a
24-hour period"; GCS "estimate assumed GCS off sedatives"; separate "Including CPAP" ventilation option.
MDCalc Centor page: "Use only in patients with recent onset (≤3 days) acute pharyngitis"; age bands and
temperature as ours. **Status: the registry is verified against MDCalc and MedCalc-Bench Verified, and
against the derivation papers only at abstract level. Row-by-row verification against the full papers
remains open and needs the PDFs supplied by the investigator.**

### D. Corrections made
No threshold or scope in `rules.py` / `imperative.py` was changed; no dataset was regenerated.

### E. Source review, final-freeze attempt (v2.3, 2026-12-21)
Requested by the investigators: "complete the outstanding clinical source review where feasible".
| Paper | Route tried (2026-12-21) | Result |
|---|---|---|
| Lim 2003 (PMC1746657) | Europe PMC search and fullTextXML; PMC article page and PDF link | abstract only (fullTextXML HTTP 500; PDF link served a download stub). Confirms again: urea > 7 mmol/L, RR ≥ 30/min, SBP < 90 or DBP ≤ 60 mmHg, age ≥ 65, "based on information available at initial hospital assessment" |
| McIsaac 1998 (PMC1228750) | as above | abstract only ("A score was developed ranging in value from 0 to 4") |
| Kline 2004 | Europe PMC (not in PMC; subscription) | abstract only: age < 50, pulse < 100, SaO2 > 94%, no unilateral leg swelling, no hemoptysis, no recent trauma or surgery, no prior PE or DVT, no hormone use |
| Wells 2000 | Europe PMC; DOI → Thieme (bot challenge) | abstract only: all 7 items and points; bands < 2 / 2–6 / > 6 and ≤ 4 / > 4; "immobilization or surgery in the previous four weeks"; item 2 worded "no alternative diagnosis" |
| Lip 2010 | Europe PMC (not in PMC; subscription) | abstract gives the acronym only |
| Vincent 1996 | Europe PMC (bibliographic record only; subscription) | nothing |
Fetching the publisher PDFs from the study server's institutional network was not permitted in this session and
was not attempted by other means. **Status unchanged: registry verified against MDCalc and MedCalc-Bench
Verified; derivation papers at abstract level only; abstracts agree with every registry row they cover; no
discrepancy found. Row-by-row verification against the full texts (in particular PERC room-air SaO2 and the
4-week/general-anaesthesia wording, Wells malignancy and immobilization definitions, all CHA2DS2-VASc item
definitions, the SOFA creatinine 5.0 boundary and vasopressor doses) needs the PDFs from the investigators.**
No rule, threshold or scope was changed in v2.3.

## Server-side checklist before freezing (Stage 0)
1. `git clone https://github.com/nikhilk7153/MedCalc-Bench-Verified` and read `calculator_implementations/`
   for these six scores; record any threshold, unit or missing-value difference in the ledger.
2. `python scripts/medcalc_external.py build --list` and confirm `NAME_MAP` against the printed names.
3. Read the six derivation papers' scoring tables; tick each row above or file a deviation.
4. If credentialed: run `mimic_structured.py validate`; report organ-level agreement with mimic-code.
