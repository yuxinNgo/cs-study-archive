import unittest
from modules.penalty_calc_v11 import late_fee_total


class TestPenaltyCalcV11(unittest.TestCase):
    def test_behavior(self):
        assert late_fee_total(500.0, 2, 0.02) == 20.0


if __name__ == "__main__":
    unittest.main()
