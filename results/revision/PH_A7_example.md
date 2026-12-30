# REVISION R1 Round 2 — post hoc analysis of archived outputs (descriptive)

## Worked audit example (synthetic natural-test case; configuration Glimmer, repeat 0)

Selected by a fixed rule: the first natural-test case by (family, variant) that is coupling-exposed, Glimmer ANCHOR exact, and has non-contiguous gold and B2-only total: **test:CURB-65#0000 | full_all** (CURB-65).

### Note

```
Patient: 70-year-old patient.
[emergency department presentation]
new-onset confusion; BUN 42 mg/dL; respiratory rate 16/min; blood pressure 84/52 mmHg.
[hospital day 2 (30 hours after presentation), after initial treatment]
alert and fully oriented; BUN 23 mg/dL; respiratory rate 18/min; blood pressure 110/81 mmHg.
```

**Question.** List every CURB-65 score that the note supports at any documented timepoint of the current episode.

### Assessment times extracted (accepted)

- `T1`: emergency department presentation — t = 0 h, episode current
- `T2`: hospital day 2 — t = 30 h, episode current

### Accepted facts (quote, value, assigned assessment)

- age = 70.0 at patient constant — "Patient: 70-year-old patient."
- confusion = True at `T1` — "new-onset confusion"
- bun = 42.0 at `T1` — "BUN 42 mg/dL"
- resp_rate = 16.0 at `T1` — "respiratory rate 16/min"
- bp = (84.0, 52.0) at `T1` — "blood pressure 84/52 mmHg"
- confusion = False at `T2` — "alert and fully oriented"
- bun = 23.0 at `T2` — "BUN 23 mg/dL"
- resp_rate = 18.0 at `T2` — "respiratory rate 18/min"
- bp = (110.0, 81.0) at `T2` — "blood pressure 110/81 mmHg"

### Rejected or dropped items

- Frozen validator audit: no extracted item was rejected for this case.

### Per-assessment score sets (ANCHOR)

- `T1`: {4}
- `T2`: {2}

**ANCHOR set:** {2, 4} (gold {2, 4}).

**One witness per score:**

- 2 at `T2` — age: 1; bp: 0; bun: 1; confusion: 0; resp_rate: 0
- 4 at `T1` — age: 1; bp: 1; bun: 1; confusion: 1; resp_rate: 0

**B2 (marginal) set:** {2, 3, 4}; totals only B2 produces: {3}.

Witness for B2-only total 3 (combines values from different assessments):
- age: 1 point(s), from constant
- bp: 1 point(s), from T1
- bun: 1 point(s), from T1, T2
- confusion: 0 point(s), from T2
- resp_rate: 0 point(s), from T1, T2

**Variables left free (no accepted evidence):** none.
