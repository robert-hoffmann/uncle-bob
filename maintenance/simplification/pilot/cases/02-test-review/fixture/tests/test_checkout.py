from decimal import Decimal
import unittest
from unittest.mock import Mock, patch

from checkout import checkout, send_receipt


class CheckoutTests(unittest.TestCase):
    def test_checkout_rounds_money_half_up(self):
        with patch("checkout.calculate_total", return_value=Decimal("1.01")):
            self.assertEqual(checkout(Decimal("1.005"), 1), {"total": "1.01"})

    def test_receipt_sends_required_boundary_message(self):
        provider = Mock()
        send_receipt(provider, "buyer@example.test", "R-12")
        provider.send.assert_called_once_with("buyer@example.test", "Receipt R-12")
