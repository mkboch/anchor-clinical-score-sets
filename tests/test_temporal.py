"""Fuzz: interval-logic executor (temporal.py) == grid model enumeration (gold.py)."""
import math
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.temporal import Stmt, event_values, status_values      # noqa: E402
from anchorcalc import gold                                            # noqa: E402

TIMES = [-9000.0, -840.0, -504.0, -200.0, 0.0, 10.0, 30.0, 60.0]


def rand_case(rng):
    cur0, cur_end = 0.0, rng.choice([0.0, 30.0, 60.0])
    stmts = []
    for _ in range(rng.randrange(0, 4)):
        d = rng.choice([x for x in TIMES if x <= cur_end])
        v = rng.random() < 0.5
        e = None
        if v and rng.random() < 0.6:
            e = rng.choice([x for x in TIMES if x <= d] + [d - 100.0])
        stmts.append((v, d, e, d >= cur0))
    t = rng.choice([x for x in TIMES if x <= cur_end])
    return stmts, t, cur0, cur_end


class TemporalFuzz(unittest.TestCase):
    def test_events_match(self):
        rng = random.Random(5)
        for i in range(6000):
            st, t, c0, c1 = rand_case(rng)
            L = rng.choice([math.inf, 672.0])
            closed = rng.random() < 0.8
            eb = math.isinf(L) and rng.random() < 0.5          # PRIOR_TO_EPISODE (A1) half the time
            a = event_values([Stmt(v, d, e, c) for v, d, e, c in st], t, L, c0, c1, closed, eb)
            b = gold._event_truths([{"v": v, "d": d, "e": e, "cur": c} for v, d, e, c in st], t, L, c0, c1,
                                   closed, eb)
            self.assertEqual(a, b, (st, t, L, c0, c1, closed, eb))

    def test_status_match(self):
        rng = random.Random(6)
        for i in range(3000):
            st, t, c0, c1 = rand_case(rng)
            closed = rng.random() < 0.8
            tc = t >= c0
            a = status_values([Stmt(v, d, None, c) for v, d, e, c in st], t, tc, c0, closed)
            b = gold._status_truths([{"v": v, "d": d, "e": None, "cur": c} for v, d, e, c in st], t, tc, c0, closed)
            self.assertEqual(a, b, (st, t, c0, closed))

    def test_no_future_leakage_for_status(self):
        # hormone use documented at presentation, stopped later: presentation stays 'on'
        s = [Stmt(True, 0.0), Stmt(False, 30.0)]
        self.assertEqual(status_values(s, 0.0, True, 0.0), {True})
        self.assertEqual(status_values(s, 30.0, True, 0.0), {False})

    def test_lookback_negative_later_does_not_cover_earlier(self):
        # "no surgery in past 4 weeks" recorded at day 2 says nothing certain about the prior visit
        self.assertEqual(event_values([Stmt(False, 30.0)], -9000.0, 672.0, 0.0, 30.0), {False, True})

    def test_prior_to_episode_excludes_in_episode_diagnosis(self):
        # A1: "no prior VTE" at presentation, DVT diagnosed on day 2 -> not *prior* VTE at day 2
        s = [Stmt(False, 0.0), Stmt(True, 30.0, 30.0)]
        self.assertEqual(event_values(s, 30.0, math.inf, 0.0, 30.0, True, True), {False})
        self.assertEqual(event_values(s, 30.0, math.inf, 0.0, 30.0, True, False), {True})   # EVER reading

    def test_prior_to_episode_undated_history_counts(self):
        # undated "history of DVT" (documented at presentation) is prior under the closed-episode axiom
        self.assertEqual(event_values([Stmt(True, 0.0)], 30.0, math.inf, 0.0, 30.0, True, True), {True})
        # without the axiom it could be an undocumented in-episode event at exactly cur0? no: e <= 0 = cur0
        self.assertEqual(event_values([Stmt(True, 0.0)], 30.0, math.inf, 0.0, 30.0, False, True), {False, True})

    def test_ever_negative_later_is_sound_for_earlier(self):
        # "no prior VTE" recorded on day 2 implies none before presentation
        self.assertEqual(event_values([Stmt(False, 30.0)], 0.0, math.inf, 0.0, 30.0), {False})


if __name__ == "__main__":
    unittest.main(verbosity=2)
