# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A5 clinical convention note: does a condition newly diagnosed during the current encounter count?

**Purpose.** This note collects source wording for the author. It does **not** decide the clinical question. The study's gold convention, frozen protocol A26, dates a newly diagnosed condition at its diagnosis. ANCHOR-onset (exploratory) encodes one operational reading of that convention. Neither reading is clinically validated.

**Sources actually retrieved for this note** (2026-12-28):
- Article records retrieved from PubMed (abstracts only). The full texts were not retrievable in this project; the PubMed/PMC connector returned no full text.
- Kline JA, Mitchell AM, Kabrhel C, Richman PB, Courtney DM. Clinical criteria to prevent unnecessary diagnostic testing in emergency department patients with suspected pulmonary embolism. *J Thromb Haemost* 2004;2(8):1247–1255. PMID 15304025. [doi:10.1111/j.1538-7836.2004.00790.x](https://doi.org/10.1111/j.1538-7836.2004.00790.x)
- Wells PS, Anderson DR, Rodger M, et al. Derivation of a simple clinical model to categorize patients probability of pulmonary embolism: increasing the models utility with the SimpliRED D-dimer. *Thromb Haemost* 2000;83(3):416–420. PMID 10744147. PubMed lists no DOI.
- Lip GYH, Nieuwlaat R, Pisters R, Lane DA, Crijns HJGM. Refining clinical risk stratification for predicting stroke and thromboembolism in atrial fibrillation using a novel risk factor-based approach: the Euro Heart Survey on atrial fibrillation. *Chest* 2010;137(2):263–272. PMID 19762550. [doi:10.1378/chest.09-1584](https://doi.org/10.1378/chest.09-1584)

**Earlier secondary sources (not re-retrieved).** The archived RULE_AUDIT, amendment A1 source check of 2026-12-21, records MDCalc, Guideline Central and UMEM wordings ("Previous, objectively diagnosed PE or DVT"; "Prior History of DVT/PE"; "No prior PE or DVT"). They are cited here only as recorded in that archive.

### PERC (Kline 2004)

**Abstract wording (PubMed).** The derivation used "3148 emergency department patients evaluated for PE". "Eight variables were included in a block rule: Age < 50 years, pulse < 100 bpm, SaO(2) > 94%, no unilateral leg swelling, no hemoptysis, no recent trauma or surgery, no prior PE or DVT, no hormone use."

**What it settles:**
- The item is worded as *prior* PE or DVT.
- The rule was derived and tested in emergency department patients being evaluated for PE, that is, at an initial assessment.

**What it does not settle:**
- Whether a PE/DVT diagnosed later in the same encounter counts as "prior" for a later re-application of the rule. The rule was not designed for that use.
- The full-text definition of "prior" (for example, whether it requires treatment) and of "recent trauma or surgery" (window, anaesthesia) are not verifiable from the abstract.

### Wells PE (Wells 2000)

**Abstract wording (PubMed).** The study population was "patients with suspected pulmonary embolism". "The following seven variables and assigned scores (in brackets) were included in the clinical prediction rule: Clinical symptoms of DVT (3.0), no alternative diagnosis (3.0), heart rate >100 (1.5), immobilization or surgery in the previous four weeks (1.5), previous DVT/PE (1.5), hemoptysis (1.0) and malignancy (1.0)."

**What it settles:**
- The item is "previous DVT/PE".
- The rule applies to patients with suspected PE at assessment.

**What it does not settle:**
- Whether an event diagnosed during the current encounter is "previous" at a later timepoint.
- The malignancy definition: active, treated within six months or palliative is the modern-variant wording, not shown in the abstract.

### CHA2DS2-VASc (Lip 2010)

**Abstract wording (PubMed).** The schema refines risk factors "in a real-world cohort of patients with AF (n = 1,084) from the Euro Heart Survey for AF". The abstract names the acronym ("the Birmingham 2009 schema (CHA(2)DS(2)-VASc acronym)") and the CHADS2 components ("Congestive heart failure, Hypertension, Age > 75, Diabetes, prior Stroke/transient ischemic attack").

**What it settles.** Nothing about timing. The abstract gives no item definitions.

**What it does not settle:**
- Whether a condition first diagnosed during the current admission, for example peripheral arterial disease found on angiography on day 3, counts at an earlier assessment of the same admission (the study's gold says no) or only from its diagnosis onward.
- Whether the diagnosis time should be taken as the onset time.

### What the archived study can and cannot say

**Under the gold convention.** The deficit is extraction-side. The frozen executor reproduces gold on gold evidence for all 513 onset cases (A5 oracle check), and most model extractions record the new condition without an event time (class c in A5_onset_decomposition.md).

**ANCHOR-onset.** It removes most of the deficit. But it implements the same convention the gold encodes (onset between the last negative and the first positive documentation), so its gain is partly by construction. It was designed after the subgroup result was known.

**Not settled by any retrieved source:**
- whether diagnosis time equals onset;
- whether in-episode diagnoses count for later reassessments of PERC, Wells or CHA2DS2-VASc.

**AUTHOR TO SUPPLY:** the clinical judgement on this convention, for the manuscript.
