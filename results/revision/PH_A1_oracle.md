# REVISION R1 Round 2 — post hoc (R2-A1 oracle provenance)

## R2-A1. Oracle-study provenance (post hoc)

### Oracle natural

- Seed 20261220; 100 families per rule × 6 rules; 4600 cases.
- Cases per rule: {'CURB-65': 800, 'PERC': 800, 'Wells PE': 800, 'CHA2DS2-VASc': 700, 'McIsaac (modified Centor)': 800, 'SOFA': 700}; per view: {'pres_only': 600, 'missing': 600, 'prior_distractor': 500, 'full_conv': 600, 'full_all': 600, 'req_pres': 600, 'req_later': 600, 'undated': 500}.
- Regenerated (family, variant, rule) list equals the archived gold-evidence rows: **True**.
- `misassign_one`-eligible cases: 2900; archived misassign_one ANCHOR rows: 2900.
- Content overlap (identical rule + latent truth) with: dev 0, dev_hard 0, pilot2 0, test 0, test_hard 0, test_stress 0, pilot1 0.
- Identical note text (same rule and view) with: dev 5, dev_hard 0, pilot2 0, test 13, test_hard 0, test_stress 3, pilot1 0.
- Shared family ids (uninformative; ids are reused across generations): dev 120, dev_hard 60, pilot2 22, test 360, test_hard 360, test_stress 0, pilot1 12.
- Archived outputs, git history (newest first): 6134c69 2026-12-21T08:37:44-05:00 v2.2 amendments (pre-docs).

### Oracle hard

- Seed 20261220; 100 families per rule × 6 rules; 4600 cases.
- Cases per rule: {'CURB-65': 800, 'PERC': 800, 'Wells PE': 800, 'CHA2DS2-VASc': 700, 'McIsaac (modified Centor)': 800, 'SOFA': 700}; per view: {'pres_only': 600, 'missing': 600, 'prior_distractor': 500, 'full_conv': 600, 'full_all': 600, 'req_pres': 600, 'req_later': 600, 'undated': 500}.
- Regenerated (family, variant, rule) list equals the archived gold-evidence rows: **True**.
- `misassign_one`-eligible cases: 2900; archived misassign_one ANCHOR rows: 2900.
- Content overlap (identical rule + latent truth) with: dev 0, dev_hard 0, pilot2 0, test 0, test_hard 7, test_stress 0, pilot1 0.
- Identical note text (same rule and view) with: dev 0, dev_hard 4, pilot2 2, test 0, test_hard 27, test_stress 0, pilot1 0.
- Shared family ids (uninformative; ids are reused across generations): dev 120, dev_hard 60, pilot2 22, test 360, test_hard 360, test_stress 0, pilot1 12.
- Archived outputs, git history (newest first): 6134c69 2026-12-21T08:37:44-05:00 v2.2 amendments (pre-docs).

### Oracle stress

- Seed 20261220; 30 families per rule × 5 rules; 1170 cases.
- Cases per rule: {'CURB-65': 240, 'PERC': 240, 'Wells PE': 240, 'McIsaac (modified Centor)': 240, 'SOFA': 210}; per view: {'pres_only': 150, 'missing': 150, 'prior_distractor': 120, 'full_conv': 150, 'full_all': 150, 'req_pres': 150, 'req_later': 150, 'undated': 150}.
- Regenerated (family, variant, rule) list equals the archived gold-evidence rows: **True**.
- `misassign_one`-eligible cases: 870; archived misassign_one ANCHOR rows: 870.
- Content overlap (identical rule + latent truth) with: dev 0, dev_hard 0, pilot2 0, test 0, test_hard 0, test_stress 0, pilot1 0.
- Identical note text (same rule and view) with: dev 0, dev_hard 0, pilot2 0, test 2, test_hard 0, test_stress 0, pilot1 0.
- Shared family ids (uninformative; ids are reused across generations): dev 0, dev_hard 0, pilot2 0, test 0, test_hard 0, test_stress 100, pilot1 0.
- Archived outputs, git history (newest first): 6134c69 2026-12-21T08:37:44-05:00 v2.2 amendments (pre-docs).

First held-out inference: 2026-12-21T23:12:50-05:00 (B1).

Pass criterion (regeneration equals archive for every oracle set): **True**.
