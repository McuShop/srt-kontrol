import unittest
from srt_kontrol import validate

class SubtitleTests(unittest.TestCase):
    def test_valid_turkish_subtitle(self):
        self.assertEqual(validate('1\n00:00:01,000 --> 00:00:03,000\nİyi günler!\n'), [])
    def test_invalid_timestamp(self):
        self.assertTrue(validate('1\n00:65:01,000 --> 00:00:03,000\nMerhaba'))
    def test_backwards_interval(self):
        self.assertTrue(validate('1\n00:00:04,000 --> 00:00:03,000\nMerhaba'))
    def test_overlap(self):
        self.assertTrue(validate('1\n00:00:01,000 --> 00:00:04,000\nBir\n\n2\n00:00:03,000 --> 00:00:05,000\nİki'))
    def test_empty(self):
        self.assertTrue(validate(''))
    def test_wrong_sequence(self):
        self.assertTrue(validate('2\n00:00:01,000 --> 00:00:03,000\nMerhaba'))
    def test_missing_caption(self):
        self.assertTrue(validate('1\n00:00:01,000 --> 00:00:03,000'))
    def test_crlf_and_bom(self):
        self.assertEqual(validate('\ufeff1\r\n00:00:01,000 --> 00:00:03,000\r\nÇalışıyor\r\n'), [])
