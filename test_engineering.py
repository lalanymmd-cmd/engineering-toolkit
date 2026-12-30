
import unittest

def concrete_volume(length, width, height):
    return length * width * height

def rebar_weight(diameter, length):
    return (diameter ** 2 / 162) * length

class TestEngineeringToolkit(unittest.TestCase):

    def test_concrete_volume(self):
        self.assertAlmostEqual(
            concrete_volume(5, 4, 3), 60
        )

    def test_rebar_weight(self):
        self.assertAlmostEqual(
            rebar_weight(16, 12), 18.963
        )

if __name__ == "__main__":
    unittest.main()
