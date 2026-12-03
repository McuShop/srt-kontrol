import unittest
from subtitle_quality import inspect_subtitles

SRT = '1\n00:00:01,000 --> 00:00:03,000\nHello world\n'
VTT = 'WEBVTT\n\nintro\n00:01.000 --> 00:03.000 align:start\nHello world\n'

class QualityTests(unittest.TestCase):
    def codes(self, text, **kw):
        return [issue.code for issue in inspect_subtitles(text, **kw)]

    def test_valid_srt(self):
        self.assertEqual(self.codes(SRT), [])

    def test_valid_vtt_with_identifier_and_settings(self):
        self.assertEqual(self.codes(VTT), [])

    def test_vtt_missing_header(self):
        self.assertIn('header', self.codes('00:01.000 --> 00:03.000\nHi', format='vtt'))

    def test_vtt_notes(self):
        self.assertEqual(self.codes('WEBVTT\n\nNOTE comment\nignore this\n\n00:01.000 --> 00:03.000\nHi'), [])

    def test_invalid_interval(self):
        self.assertIn('interval', self.codes(SRT.replace('03,000', '00,000')))

    def test_reading_speed(self):
        self.assertIn('reading_speed', self.codes(SRT, max_cps=4))

    def test_line_length(self):
        self.assertIn('line_length', self.codes(SRT, max_line_length=8))

    def test_missing_text(self):
        self.assertIn('caption', self.codes(SRT.replace('Hello world', '')))

    def test_vtt_overlap_allowed(self):
        self.assertEqual(self.codes(VTT + '\n00:02.000 --> 00:04.000\nHi'), [])

    def test_srt_overlap(self):
        self.assertIn('overlap', self.codes(SRT + '\n2\n00:00:02,000 --> 00:00:04,000\nHi'))

    def test_bad_number(self):
        self.assertIn('sequence', self.codes(SRT.replace('1\n', '2\n', 1)))

    def test_bom(self):
        self.assertEqual(self.codes('\ufeff'+VTT.replace('\n','\r\n')), [])
