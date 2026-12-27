import unittest
from clip_planning import *

class TestTimestampParsing(unittest.TestCase):
    def test_timestamp(self):
        self.assertEqual(parse_timestamp("01:02.5"), 62.5)
        with self.assertRaises(ValueError):
            parse_timestamp("01:60")

class TestTimestampFormatting(unittest.TestCase):
    def test_carry(self):
        self.assertEqual(format_timestamp(59.9999), "00:01:00.000")

class TestClipRangeValidation(unittest.TestCase):
    def test_bounds(self):
        self.assertEqual(validate_range([0, 1], 2), (0, 1))
        with self.assertRaises(ValueError):
            validate_range([1, 3], 2)

class TestBatchValidation(unittest.TestCase):
    def test_empty_batch(self):
        with self.assertRaises(ValueError):
            validate_batch([], 10)
        self.assertEqual(validate_batch([[0, 1]], 10), [(0, 1)])

class TestOverlapDetection(unittest.TestCase):
    def test_touching_ranges(self):
        self.assertEqual(overlapping_pairs([(0, 2), (2, 3), (1, 4)]), [(0, 2), (1, 2)])

class TestBatchRuntime(unittest.TestCase):
    def test_runtime(self):
        self.assertEqual(batch_runtime([(1, 3), (4, 7)]), 5)
        self.assertEqual(batch_runtime([]), 0)

class TestEqualClipSplitting(unittest.TestCase):
    def test_split(self):
        self.assertEqual(split_range(0, 6, 3), [(0, 2), (2, 4), (4, 6)])
        with self.assertRaises(ValueError):
            split_range(0, 6, 0)

class TestIntervalMerging(unittest.TestCase):
    def test_merge(self):
        self.assertEqual(merge_ranges([(3, 5), (0, 2), (1, 4), (8, 9)]), [(0, 5), (8, 9)])

class TestCaptionWrapping(unittest.TestCase):
    def test_wrap(self):
        self.assertEqual(wrap_caption("one two three", 7), "one two\nthree")

class TestExportSizeEstimates(unittest.TestCase):
    def test_estimate(self):
        self.assertEqual(estimate_bytes([(0, 8)], 1), 1_000_000)
        with self.assertRaises(ValueError):
            estimate_bytes([], -1)

