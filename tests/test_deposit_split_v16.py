import unittest
from modules.deposit_split_v16 import split_deposit_amount


class TestDepositSplitV16(unittest.TestCase):
    def test_behavior(self):
        assert split_deposit_amount(1000.0, 100) == (990.0, 10.0)


if __name__ == "__main__":
    unittest.main()
