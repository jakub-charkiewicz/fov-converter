import unittest

from fov import convert, to_vertical


class TestFOV(unittest.TestCase):
    def test_cs2_to_call_of_duty(self):
        # CS2's locked 90 (horizontal at 4:3) is about 106.3 across a 16:9 screen
        r = convert(90, "cs2", "cod")
        self.assertEqual(r["value"], 106.3)
        self.assertEqual(r["vertical"], 73.7)
        self.assertEqual(r["horizontal_on_screen"], 106.3)

    def test_apex_slider_compression(self):
        # 110 on Apex's slider is 108.5 degrees at 4:3
        self.assertAlmostEqual(convert(110, "apex", "h43")["value"], 108.5, places=1)

    def test_round_trip(self):
        for game in ("apex", "cod", "overwatch", "r6", "bf6", "rust", "tarkov", "hunt"):
            v = to_vertical(95, game)
            back = convert(95, game, game)["value"]
            self.assertAlmostEqual(back, 95, places=1, msg=game)
            self.assertGreater(v, 0)

    def test_vertical_games_ignore_screen(self):
        a = convert(70, "r6", "rust", "16:9", "21:9")
        self.assertEqual(a["value"], 70.0)

    def test_out_of_range(self):
        r = convert(120, "cod", "overwatch")
        self.assertFalse(r["in_range"])
        self.assertEqual(r["closest_allowed"], 103)


if __name__ == "__main__":
    unittest.main()
