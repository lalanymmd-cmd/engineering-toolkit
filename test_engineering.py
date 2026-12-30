
import unittest

from engineering import (
    concrete_volume,
    rebar_weight,
    rectangle_area
)


class TestEngineeringToolkit(unittest.TestCase):

    def test_concrete_volume(self):
        self.assertAlmostEqual(
            concrete_volume(5, 4, 3), 60
        )

    def test_rebar_weight(self):
        self.assertAlmostEqual(
            rebar_weight(16, 12), 18.963,
            places=3
        )

    def test_rectangle_area(self):
        self.assertAlmostEqual(
            rectangle_area(5, 4), 20
        )

    def test_invalid_dimensions(self):
        with self.assertRaises(ValueError):
            concrete_volume(-5, 4, 3)


if __name__ == "__main__":
    unittest.main()
