"""Deterministic unit normalization (v2.2 amendment A8; external findings E1/E3).

Canonical units: BUN mg/dL, temperature °C, creatinine mg/dL, bilirubin mg/dL.
Accepted alternatives (exact published conversions):
  urea mmol/L  -> BUN mg/dL      x 2.8     (urea nitrogen 28 g/mol)
  °F           -> °C             (F - 32) x 5/9
  creatinine µmol/L -> mg/dL     / 88.4
  bilirubin  µmol/L -> mg/dL     / 17.1
Any other unit is rejected. The generator (F4 renderer) and the parser use these same
functions, so a value written in an alternative unit normalizes to exactly the gold value.
"""
from __future__ import annotations
import re

CANONICAL = {"bun": "mg/dL", "temp": "°C", "creatinine": "mg/dL", "bilirubin": "mg/dL"}
ALTERNATIVE = {
    # key: (unit label, canonical -> alternative, alternative -> canonical, decimals when rendered)
    "bun": ("mmol/L", lambda x: x / 2.8, lambda u: u * 2.8, 1),
    "temp": ("°F", lambda c: c * 9 / 5 + 32, lambda f: (f - 32) * 5 / 9, 1),
    "creatinine": ("µmol/L", lambda x: x * 88.4, lambda u: u / 88.4, 0),
    "bilirubin": ("µmol/L", lambda x: x * 17.1, lambda u: u / 17.1, 0),
}
# quote tokens that reveal an alternative unit
ALT_TOKEN = {"bun": r"mmol", "temp": r"°\s*F\b|\bF\b|fahrenheit", "creatinine": r"[µu]mol|micromol",
             "bilirubin": r"[µu]mol|micromol"}


def _norm_unit(u: str) -> str:
    return re.sub(r"[\s°]", "", (u or "")).lower().replace("μ", "µ").replace("micromol", "µmol").replace("umol", "µmol")


def classify(key: str, unit: str | None) -> str | None:
    """'canonical', 'alternative', or None (unknown unit). Missing unit = canonical."""
    if unit in (None, ""):
        return "canonical"
    u = _norm_unit(unit)
    canon = {"bun": {"mg/dl"}, "temp": {"c", "celsius"}, "creatinine": {"mg/dl"}, "bilirubin": {"mg/dl"}}[key]
    alt = {"bun": {"mmol/l"}, "temp": {"f", "fahrenheit"}, "creatinine": {"µmol/l"}, "bilirubin": {"µmol/l"}}[key]
    if u in canon:
        return "canonical"
    if u in alt:
        return "alternative"
    return None


def to_canonical(key: str, value: float, unit: str | None) -> float:
    kind = classify(key, unit)
    if kind is None:
        raise ValueError(f"unknown unit {unit!r} for {key}")
    return value if kind == "canonical" else ALTERNATIVE[key][2](value)


def render_alternative(key: str, canonical_value: float):
    """Return (written number, unit label, canonical value implied by the written number)."""
    label, to_alt, to_can, dec = ALTERNATIVE[key]
    written = round(to_alt(canonical_value), dec)
    if dec == 0:
        written = int(written)
    return written, label, to_can(written)
