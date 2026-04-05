"""test bot command helpers"""

import unittest

from module.download_list_parser import parse_download_list_ranges


class BotCommandTestCase(unittest.TestCase):
    """Tests for bot command helper functions."""

    def test_parse_download_list_ranges_with_single_ids(self):
        self.assertEqual(
            parse_download_list_ranges("1359,1354,1221"),
            [(1359, 1359), (1354, 1354), (1221, 1221)],
        )

    def test_parse_download_list_ranges_with_mixed_segments(self):
        self.assertEqual(
            parse_download_list_ranges("7868,7878,7888-7897,9556-9559"),
            [(7868, 7868), (7878, 7878), (7888, 7897), (9556, 9559)],
        )

    def test_parse_download_list_ranges_with_spaces(self):
        self.assertEqual(
            parse_download_list_ranges("  100 - 105 , 120  "),
            [(100, 105), (120, 120)],
        )

    def test_parse_download_list_ranges_invalid_reverse_range(self):
        with self.assertRaises(ValueError):
            parse_download_list_ranges("200-100")

    def test_parse_download_list_ranges_invalid_empty_token(self):
        with self.assertRaises(ValueError):
            parse_download_list_ranges("100,,200")

    def test_parse_download_list_ranges_invalid_not_number(self):
        with self.assertRaises(ValueError):
            parse_download_list_ranges("abc")
