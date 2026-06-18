import unittest

from pos_logic import (
    HighlandsPOS,
    InvalidQuantityError
)


class TestHighlandsPOS(unittest.TestCase):

    def setUp(self):
        self.pos = HighlandsPOS()

    def test_calculate_total(self):

        self.pos.current_order = [
            {
                "code": "P1",
                "quantity": 2
            },
            {
                "code": "F1",
                "quantity": 1
            }
        ]

        expected = (
            35000 * 2 +
            55000 * 1
        )

        self.assertEqual(
            self.pos.calculate_total(),
            expected
        )

    def test_invalid_quantity(self):

        with self.assertRaises(
            InvalidQuantityError
        ):
            self.pos.add_to_order(
                "P1",
                -1
            )


if __name__ == "__main__":
    unittest.main()