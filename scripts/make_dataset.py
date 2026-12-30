"""Build frozen dev/test splits (family-level; renderer F3 held out of dev).

    python -I scripts/make_dataset.py --dev-families 20 --test-families 60 --out data
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.generator import generate   # noqa: E402


def write(cases, path):
    with open(path, "w") as fh:
        for c in cases:
            fh.write(json.dumps(c, default=list, sort_keys=True) + "\n")
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pilot(cases, per_rule=2, seed=0, exclude=()):
    """Stratified pilot: per rule, families covering each renderer; all views of each
    chosen family (keeps pairing). Never take the first N rows: files are rule-ordered.
    `exclude`: family ids already used (Pilot 2 never reuses Pilot 1 families)."""
    import random
    from collections import defaultdict
    rng = random.Random(seed)
    fams = defaultdict(lambda: defaultdict(list))
    for c in cases:
        if c["family"] not in exclude:
            fams[c["rule"]][c["render_family"]].append(c["family"])
    chosen = set()
    for rule, by_r in sorted(fams.items()):
        rends = sorted(by_r)
        for i in range(per_rule):
            pool = sorted(set(by_r[rends[i % len(rends)]]) - chosen)
            chosen.add(rng.choice(pool))
    return [c for c in cases if c["family"] in chosen]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dev-families", type=int, default=20)
    ap.add_argument("--test-families", type=int, default=60)
    ap.add_argument("--stress-families", type=int, default=20)
    ap.add_argument("--hard-dev-families", type=int, default=10)
    ap.add_argument("--hard-test-families", type=int, default=60)
    ap.add_argument("--out", default="data")
    ap.add_argument("--pilot1", default="archive/v2.1/pilot1_families.txt",
                    help="family ids used in Pilot 1 (excluded from Pilot 2)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    # seeds 101/202/303 and renderers F1-F3 are unchanged from v2.1: notes are byte-identical,
    # only gold changes where amendment A1 applies. F4 sets are new (A10).
    sets = {
        "dev": generate(a.dev_families, seed=101, families=("F1", "F2")),
        "test": generate(a.test_families, seed=202, families=("F1", "F2", "F3")),
        "test_stress": generate(a.stress_families, seed=303, families=("F1", "F2", "F3"), stress=True),
        "dev_hard": generate(a.hard_dev_families, seed=404, families=("F4",)),
        "test_hard": generate(a.hard_test_families, seed=505, families=("F4",)),
    }
    for name, cs in sets.items():
        for c in cs:
            c["split"], c["family"] = name, f"{name}:{c['family']}"
    used = {l.strip() for l in open(a.pilot1)} if Path(a.pilot1).exists() else set()
    p2 = pilot(sets["dev"], 3, seed=2, exclude=used) + pilot(sets["dev_hard"], 1, seed=3)
    assert not ({c["family"] for c in p2} & used), "Pilot 2 must not reuse Pilot 1 families"
    sets["pilot2"] = p2
    manifest = {k: {"n": len(v), "families": len({c["family"] for c in v}),
                    "sha256": write(v, out / f"{k}.jsonl")} for k, v in sets.items()}
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
