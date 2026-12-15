import unittest
from yearfrac import d30360e


class Test_d30360e(unittest.TestCase):

    def test_february_endpoints(self):
        self.assertEqual(d30360e(2024, 2, 28, 2024, 3, 1, False), 3 / 360)
        self.assertEqual(d30360e(2024, 2, 29, 2024, 3, 1, False), 1 / 360)
        self.assertEqual(d30360e(2023, 2, 28, 2023, 3, 1, False), 1 / 360)
        self.assertEqual(d30360e(2024, 2, 1, 2024, 2, 28, False), 27 / 360)
        self.assertEqual(d30360e(2024, 2, 1, 2024, 2, 29, False), 29 / 360)
        self.assertEqual(d30360e(2024, 2, 1, 2024, 2, 29, True), 28 / 360)

    def test1(self):
        x = d30360e(2018, 12, 15, 2019, 3, 1, False)
        self.assertEquals(round(x, 8), 0.21111111)

    def test2(self):
        x = d30360e(2018, 12, 15, 2019, 3, 1, True)
        self.assertEquals(round(x, 8), 0.21111111)


# run
if __name__ == '__main__':
    unittest.main()
