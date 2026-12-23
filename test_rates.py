import unittest

from rates import retention


class RetentionTests(unittest.TestCase):
    def test_count_doubles_while_retention_falls(self):
        self.assertEqual(retention(12, 40), 0.30)
        self.assertEqual(retention(24, 100), 0.24)

    def test_boundaries(self):
        self.assertEqual(retention(0, 8), 0)
        self.assertEqual(retention(8, 8), 1)

    def test_impossible_cohorts(self):
        for counts in [(0, 0), (-1, 10), (11, 10)]:
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                retention(*counts)
