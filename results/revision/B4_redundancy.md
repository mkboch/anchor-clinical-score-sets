# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## B4. Supplement redundancy check (proposals only; nothing deleted)

**Method.** Text extracted with `pdftotext -layout` from `ANCHOR_Manuscript_Final.pdf` (sha256 880cb502…) and `ANCHOR_Supplementary_Information_Final.pdf` (sha256 87133f1c…), then compared table by table.

| pair | relationship | proposal |
|---|---|---|
| **Table S32** vs **Table S13** (T1 and T1-H rows) | **Exact duplicate.** Every S32 value (events, case rate and CI, family events, family rate and CI) equals the S13 T1 rows; S32's "H events" column equals the S13 T1-H event counts | Delete S32 and cite S13 in the main text (Section 4.2: "Supplementary Table S13") |
| **Table S33** vs **Tables S5 and S14** | **Duplicate subset.** S33's ANCHOR/B0/B2/B5 exact, ANCHOR sound and ANCHOR FD equal the S5 rows; the T1 upper column equals the S14 T1 rows | Delete S33, or keep it as the single compact hard-test summary and cite S5 and S14 for details |
| Main **Table 1** vs **Table S4** | Main Table 1 is a subset of S4 (ANCHOR, B0, B2, B5 exact; A and B0 sound) | Keep; it is the main summary. State "subset of Table S4" in the caption |
| Main **Table 2** vs **Table S7** | Main Table 2 gives the S7 point estimates without CIs | Keep; the caption already points to the supplement |
| Main **Table 3** vs **Tables S21 and S22** | Main Table 3 equals the "All" column of S21/S22 for ANCHOR, B1, ANCHOR-D, B1-D and B0-C | Keep, or reference the S21/S22 "All" column |
| Tables S26–S31 and S33 | Supplement §S8 says these tables were moved from the main text ("The main article retains the three outcome tables, four figures…"). They are not duplicates of main-text tables | No action. State in the response that they were moved, not duplicated |

**Note for the author.** In the `pdftotext` output, the Config. labels of Tables S21/S22 appear shifted relative to the data rows. This was checked on the rendered page (supplement p. 17): the PDF itself is correct, so this is an extraction artifact only, not a typesetting defect.
