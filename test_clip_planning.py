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

