# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## B2. Error-analysis provenance (R3.5), read from the archive only

**Archived files** (branch `v2.3-amendment`, commit bc6352f, 2026-12-22 03:44 −0500):
- `server_tools/full_error_analysis.py`
- `results/full/error_analysis/error_analysis.md`
- `results/full/error_analysis/error_cases.csv` (376 case-repeats)
- `RUN_LOG.md` (entry 2026-12-22 04:00)

| question | answer from the archive |
|---|---|
| Who or what assigned the error categories? | A **deterministic script**, `server_tools/full_error_analysis.py`, assigns every category from the archived row metrics and a comparison of parsed extraction facts with the gold facts. No case was categorized by hand. The script header says it was written for "CLAUDE_CODE_FULL.md Part C.4" (the instruction file for the AI coding agent that ran the study's CPU steps), using the Pilot 2 template `server_tools/pilot2_analysis.py` section 9. |
| Selection of the 376 case-repeats | Fixed in code "before reading any note": every ANCHOR and ANCHOR-H case-repeat that is false-determinate (all repeats present), plus per configuration a random sample of 50 non-exact repeat-0 ANCHOR cases (`random.Random(0).sample` over sorted case ids). |
| Written category definitions | Yes, in code (quoted verbatim below). The primary cause is the first flag in the fixed order. |
| Did any LLM assist categorization? | No model is called during categorization: the script imports only frozen deterministic modules (executor, generator, parser, rules). The script itself was produced within the AI-assisted coding workflow named in its header. Whether and how the author reviewed the script's logic before use is **NOT RECORDED IN ARCHIVE — author to supply.** |
| Were categories checked? | The archive records an automatic check: the frozen executor on gold evidence reproduced gold for every listed case-repeat, and no case received the residual class "executor or gold semantics" (RUN_LOG 2026-12-22 04:00; error_analysis.md §3). Independent or human verification of the category assignments is **NOT RECORDED IN ARCHIVE — author to supply.** |

### Category definitions (verbatim from `server_tools/full_error_analysis.py`, `classify()`)

```
ORDER = ["invalid output", "requested timepoint", "extraction value", "episode", "timepoint", "event timing",
         "spurious observation", "executor or gold semantics"]

if num(r["parse_ok"]) != 1.0 or ev is None:                       -> "invalid output"
else:
    if num(r.get("req_correct_sem")) == 0.0:                      -> "requested timepoint"
    if (num(r.get("ev_recall")) or 0) < 1.0:                      -> "extraction value"
    if tp_episode is not None and tp_episode < 1.0:               -> "episode"
    if (strict_attribution_sem is not None and < 1.0) or (tp_timing is not None and < 1.0):  -> "timepoint"
    if event_timing is not None and event_timing < 1.0:           -> "event timing"
    if ev_precision is not None and ev_precision < 1.0:           -> "spurious observation"
    if not flags:                                                 -> "executor or gold semantics"
primary = next(k for k in ORDER if k in flags)
```

**Plain-language definitions** (for the supplement; the field meanings come from `anchorcalc/metrics.py extraction_quality`):

| category | definition |
|---|---|
| invalid output | the extraction did not parse into valid evidence |
| requested timepoint | the requested-timepoint field did not identify the gold requested (or conventional) assessment, under the predeclared semantic equivalence |
| extraction value (manuscript: "value extraction") | fewer than all gold facts were recovered with matching variable, value and overlapping quote (fact recall < 1). This includes missed facts as well as wrong values |
| episode | an aligned model timepoint was assigned the wrong episode (current or prior) |
| timepoint | a recovered fact was attributed to the wrong timepoint, or an aligned timepoint's time differed from gold by more than max(6 h, 10%) |
| event timing | a gold event time was not reproduced within max(24 h, 15% of the lag), or a model event time was given where gold has none |
| spurious observation | the extraction contained an observation matching no gold fact (precision < 1) |
| executor or gold semantics | none of the above; flagged as a potential defect for manual review (zero cases) |

The manuscript's counts reproduce from `error_analysis.md` §1 for the 85 repeat-0 ANCHOR FD outcomes: extraction value 58, requested timepoint 15, spurious observation 11, timepoint 1.
