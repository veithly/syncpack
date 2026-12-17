import itertools
import random
import unittest

from syncpack import maximum, valid


def brute_ok(ws, d):
    for x in ws:
        for y in ws:
            if any(x.endswith(y[:k]) for k in range(1, len(x))):
                return False
            if x != y and sum(x[k]!=y[k] for k in range(len(x))) < d:
                return False
    return True


def brute(ws, d):
    for n in range(len(ws), -1, -1):
        if any(brute_ok(c, d) for c in itertools.combinations(ws, n)):
            return n


class Codes(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(maximum([]), ())
        self.assertTrue(valid([]))

    def test_duplicates(self):
        self.assertFalse(valid(["az", "az"]))
        self.assertEqual(maximum(["az", "az"]), ("az",))

    def test_self(self):
        self.assertEqual(maximum(["aba", "aaa", "bab"]), ())

    def test_one_way_overlap(self):
        self.assertFalse(valid(["abc", "cde"]))
        self.assertFalse(valid(["cde", "abc"]))
        self.assertFalse(valid(["abc", "bcd"]))

    def test_distance(self):
        self.assertTrue(valid(["a0z", "a1z"]))
        self.assertFalse(valid(["a0z", "a1z"], 2))
        self.assertEqual(len(maximum(["a", "b", "c"], 2)), 1)

    def test_bad_values(self):
        for fn in (maximum, valid):
            for ws, d in [([""], 1), (["a", "ab"], 2), (["a"], -1), ([], True), ([2], 1)]:
                with self.assertRaises(ValueError):
                    fn(ws, d)

    def test_brute(self):
        rng = random.Random(9103)
        for _ in range(300):
            alphabet = rng.choice(["xy", "αβγ", "ATGC"])
            width = rng.randrange(1,7)
            n = rng.randrange(1,10)
            ws = sorted({"".join(rng.choices(alphabet, k=width)) for _ in range(n)})
            d = rng.randrange(width+2)
            found = maximum(iter(ws), d)
            self.assertTrue(valid(found, d))
            self.assertTrue(set(found) <= set(ws))
            self.assertEqual(maximum(reversed(ws), d), found)
            self.assertEqual(len(found), brute(ws, d))
