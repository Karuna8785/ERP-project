"""Unit tests for treasury business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.treasury.validators import TreasuryValidator


class TestTreasuryValidator(unittest.TestCase):
    """Verify domain validation rules across treasury entities."""

    VALIDATOR_METHODS = ["validate_bankaccount_record", "validate_cashflowforecast_record", "validate_exchangecontract_record", "validate_letterofcredit_record", "validate_bankguarantee_record", "validate_investmentsecurity_record", "validate_loanfacility_record", "validate_interestaccrual_record", "validate_liquiditypool_record", "validate_treasurydeal_record", "validate_hedgingcontract_record", "validate_sweeprule_record", "validate_counterpartylimit_record", "validate_dividendrecord_record", "validate_leasecontract_record", "validate_financialratio_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(TreasuryValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(TreasuryValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(TreasuryValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
