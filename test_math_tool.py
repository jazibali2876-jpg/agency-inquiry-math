import unittest
from math_tool import calculate


class CampaignTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(list(calculate(2400, 40, 12, 3, 1600).values()),
                         [60, 200, 400, 2400])

    def test_no_leads(self):
        self.assertEqual(list(calculate(100, 0, 0, 0, 500).values()),
                         [None, None, None, -100])

    def test_invalid(self):
        for args in [(1, 1, 2, 0, 1), (1, 2, 1, 2, 1), (-1, 1, 0, 0, 1),
                     (1, 1.5, 1, 1, 1), ("NaN", 1, 1, 1, 1)]:
            with self.assertRaises(ValueError):
                calculate(*args)
