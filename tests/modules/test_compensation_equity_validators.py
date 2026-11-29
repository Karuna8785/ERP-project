"""Unit tests for compensation_equity business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.compensation_equity.validators import CompensationEquityValidator


class TestCompensationEquityValidator(unittest.TestCase):
    """Verify domain validation rules across compensation_equity entities."""

    VALIDATOR_METHODS = ["validate_equityplanscheme_record", "validate_optiongrantagreement_record", "validate_vestingschedulerule_record", "validate_exercisenoticeorder_record", "validate_captableshareholder_record", "validate_sharerepurchasebuyback_record", "validate_annualbonuspool_record", "validate_longtermincentiveplan_record", "validate_salarybenchmarksurvey_record", "validate_fairmarketvaluation409a_record", "validate_dividendsdistribution_record", "validate_stockoptioncancellation_record", "validate_form16statutoryfiling_record", "validate_executiveperformancescore_record", "validate_equityclawbackrule_record", "validate_secondarysalewindow_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(CompensationEquityValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(CompensationEquityValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(CompensationEquityValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
