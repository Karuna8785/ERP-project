"""Unit tests for treasury_derivatives business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.treasury_derivatives.validators import TreasuryDerivativesValidator


class TestTreasuryDerivativesValidator(unittest.TestCase):
    """Verify domain validation rules across treasury_derivatives entities."""

    VALIDATOR_METHODS = ["validate_interestrateswapcontract_record", "validate_fxforwardcontract_record", "validate_commodityfuturehedge_record", "validate_currencyoptionstrategy_record", "validate_marktomarketvaluation_record", "validate_isdamasteragreement_record", "validate_collateralmargincall_record", "validate_creditdefaultswapspread_record", "validate_hedgeeffectivenesstest_record", "validate_greeksrisksensitivity_record", "validate_counterpartycreditrisk_record", "validate_yieldcurveinterpolation_record", "validate_derivativessettlemententry_record", "validate_treasuryexposureforecast_record", "validate_regulatoryemirfiling_record", "validate_basisriskmeasurement_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(TreasuryDerivativesValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(TreasuryDerivativesValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(TreasuryDerivativesValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
