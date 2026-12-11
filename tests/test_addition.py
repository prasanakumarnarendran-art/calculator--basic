import unittest

from pydantic import ValidationError

from app.api.routes.addition import add
from app.schemas.addition import AdditionRequest
from app.services.addition import add_numbers


class AdditionTests(unittest.TestCase):
    def test_adds_integers(self) -> None:
        self.assertEqual(add_numbers(12, 8), 20)

    def test_adds_decimal_values(self) -> None:
        self.assertAlmostEqual(add_numbers(1.25, 2.5), 3.75)

    def test_endpoint_returns_sum(self) -> None:
        response = add(AdditionRequest(first_number=12, second_number=8))
        self.assertEqual(response.result, 20)

    def test_request_requires_both_named_fields(self) -> None:
        with self.assertRaises(ValidationError):
            AdditionRequest(first_number=12)


if __name__ == "__main__":
    unittest.main()
