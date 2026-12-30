"""External check on MedCalc-Bench Verified (CC-BY-SA 4.0), no new labels.

build: select overlapping calculators and write cases in the run format.
score: after run_vllm.py on the built file, report
  (1) official-label accuracy under the benchmark convention (earliest current timepoint,
      missing = normal) for ANCHOR-extraction vs B1-LLM-point vs B0;
  (2) how often the official label lies in ANCHOR's anchor-conditional score set;
  (3) prevalence of notes with >= 2 current timepoints carrying a calculator input.

    python -I scripts/medcalc_external.py build --split test --out data/medcalc_test.jsonl
    python -I scripts/medcalc_external.py score --cases data/medcalc_test.jsonl --runs runs/
Print the dataset's calculator names first (--list) and confirm the mapping below by hand.
"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.executor import execute_anchor, execute_point             # noqa: E402
from anchorcalc.llm_io import parse_extract, parse_point, parse_direct    # noqa: E402
from anchorcalc.rules import RULES                                        # noqa: E402

# substring of MedCalc-Bench "Calculator Name" -> registry rule (VERIFY with --list)
NAME_MAP = {
    "CURB-65": "CURB-65",
    "PERC Rule": "PERC",
    "Wells' Criteria for Pulmonary Embolism": "Wells PE",
    "CHA2DS2-VASc": "CHA2DS2-VASc",
    "Centor Score": "McIsaac (modified Centor)",
    "Sequential Organ Failure Assessment": "SOFA",
}


def build(a):
    from datasets import load_dataset   # pip install datasets
    ds = load_dataset("nsk7153/MedCalc-Bench-Verified", split=a.split, revision=a.revision)
    if a.list:
        for k, n in Counter(ds["Calculator Name"]).most_common():
            print(n, k)
        return
    n = 0
    with open(a.out, "w") as fh:
        for row in ds:
            rule = next((r for k, r in NAME_MAP.items() if k.lower() in row["Calculator Name"].lower()), None)
            if rule is None:
                continue
            case = {"rule": rule, "family": f"medcalc-{a.split}:{row['Note ID']}:{row['Row Number']}",
                    "external_split": a.split,
                    "variant": "external", "task": "convention", "note": row["Patient Note"],
                    "question": row["Question"] + " If the question names no timepoint, use the score's "
                                "standard timepoint (presentation/admission; SOFA: first 24 hours of ICU stay).",
                    "official": float(row["Ground Truth Answer"]), "lower": row.get("Lower Limit"),
                    "upper": row.get("Upper Limit"), "gold": [], "anchors": [], "facts": [], "requested": None}
            fh.write(json.dumps(case) + "\n")
            n += 1
    print(f"wrote {n} cases to {a.out}")


def _boundary_flags(ev):
    """E5/E6: evidence that sits on a SOFA boundary where MedCalc-Bench Verified differs from ours."""
    flags = set()
    for o in ev.obs:
        if o.var == "renal" and o.raw[0] == "creatinine" and o.raw[1] == 5.0:
            flags.add("E5")
        if o.var == "pf" and o.raw[1] and 199 <= o.raw[0] < 200:
            flags.add("E6")
    return flags


def score(a):
    """Benchmark convention = the score's standard timepoint and missing = normal.
    A timepoint the model marks as requested is preserved; otherwise the executor
    applies the convention (earliest current timepoint). Reported per model:
    accuracy, determinate rate, accuracy among determinate answers, label coverage
    of ANCHOR's set, mean set size, and prevalence of >=2 current timepoints."""
    import dataclasses
    from anchorcalc.rules import make_registry
    medcalc_rules = make_registry(sofa_boundaries="medcalc")
    cases = [json.loads(l) for l in open(a.cases)]
    split = Path(a.cases).stem
    ext = {c.get("external_split") for c in cases}
    assert len(ext) == 1, "never mix MedCalc-Bench train and test cases in one file"
    ext = ext.pop()
    descriptive_only = ext == "train" and not a.train_accuracy
    print(f"== MedCalc-Bench Verified, split '{ext}'" + (" (TRAIN: descriptive prevalence only; never pooled with "
          "held-out test results)" if ext == "train" else " (held-out test)"))
    for mdir in sorted(p for p in Path(a.runs).iterdir() if p.is_dir()):
        def read(route):
            p = mdir / f"{split}.{route}.r{a.rep}.jsonl"
            return {json.loads(l)["id"]: json.loads(l)["text"] for l in open(p)} if p.exists() else {}
        ex, pt, di = read("extract"), read("point"), read("direct")
        k = Counter()
        sizes = []
        for c in cases:
            cid = f'{c["family"]}|{c["variant"]}'
            rule = RULES[c["rule"]]
            off = int(round(c["official"] * rule.scale))
            k["n"] += 1
            ev = parse_extract(c, ex[cid])[0] if cid in ex else None
            if ev is None:
                k["extract_invalid"] += 1
            else:
                for miss, tag in (("normal", "conv_normal"), ("medcalc", "conv_medcalc"),
                                  ("unknown", "conv_unknown")):
                    if descriptive_only:
                        break
                    try:
                        r = execute_anchor(rule, ev, missing=miss)
                    except ValueError:
                        k[f"{tag}_error"] += 1
                        continue
                    k[f"{tag}_correct"] += r.scores == {off}
                    k[f"{tag}_determinate"] += len(r.scores) == 1
                    k[f"{tag}_det_correct"] += len(r.scores) == 1 and r.scores == {off}
                    k[f"{tag}_label_in_set"] += off in r.scores
                    if tag == "conv_unknown":
                        sizes.append(len(r.scores))
                if not descriptive_only:
                    for fl in _boundary_flags(ev):
                        k[f"boundary_flag_{fl}"] += 1
                    if c["rule"] == "SOFA":
                        try:
                            rs = execute_anchor(medcalc_rules["SOFA"], ev, missing="medcalc")
                            k["sofa_medcalc_boundaries_correct"] += rs.scores == {off}
                        except ValueError:
                            pass
                cur = [x for x in ev.anchors if x.episode == "current"]
                k["requested_by_model"] += ev.requested is not None
                k["multi_current_timepoints"] += len(cur) >= 2
                try:
                    allr = execute_anchor(rule, dataclasses.replace(ev, requested=None, task="all"), missing="normal")
                    k["timepoint_dependent"] += len(set(allr.per_anchor.values())) >= 2
                    if not descriptive_only:
                        k["label_in_all_timepoint_set"] += off in allr.scores
                except ValueError:
                    pass
            if descriptive_only:
                continue
            if cid in pt:
                ev2 = parse_point(c, pt[cid])
                k["b1_correct"] += bool(ev2) and execute_point(rule, ev2, "first", "normal").scores == {off}
            if cid in di:
                s = parse_direct(di[cid], rule.scale)
                k["b0_correct"] += bool(s) and s == {off}
        n = k["n"] or 1
        print(f"\n{mdir.name}  (n={k['n']}; mean ANCHOR set size, unknown-not-normal: "
              f"{(sum(sizes) / len(sizes)) if sizes else float('nan'):.2f})")
        for kk, v in sorted(k.items()):
            if kk != "n":
                print(f"  {kk:32s} {v:5d}  ({v / n:.3f})")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--split", default="test")
    b.add_argument("--revision", default=None, help="pin a dataset commit")
    b.add_argument("--out", default=None, help="default data/medcalc_<split>.jsonl")
    b.add_argument("--list", action="store_true")
    s = sub.add_parser("score")
    s.add_argument("--cases", required=True)
    s.add_argument("--runs", default="runs")
    s.add_argument("--rep", type=int, default=0)
    s.add_argument("--train-accuracy", action="store_true",
                   help="also score labels on the TRAIN split (only if their provenance matches the test labels)")
    a = ap.parse_args()
    if a.cmd == "build" and a.out is None:
        a.out = f"data/medcalc_{a.split}.jsonl"
    build(a) if a.cmd == "build" else score(a)


if __name__ == "__main__":
    main()
