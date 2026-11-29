"""Unit tests for customs_trade business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.customs_trade.validators import CustomsTradeValidator


class TestCustomsTradeValidator(unittest.TestCase):
    """Verify domain validation rules across customs_trade entities."""

    VALIDATOR_METHODS = ["validate_customsdeclarationform_record", "validate_harmonizedtariffschedule_record", "validate_countryoforigincert_record", "validate_exportcontrolclassification_record", "validate_sanctionpartyscreening_record", "validate_importdutyassessment_record", "validate_freetradeagreementclaim_record", "validate_bondedwarehouselog_record", "validate_antidumpingmeasure_record", "validate_carnetguarantee_record", "validate_customsbrokerengagement_record", "validate_letterofcreditcustoms_record", "validate_tariffpreferencerule_record", "validate_tradedisputefiling_record", "validate_inspectionreleaseorder_record", "validate_dutydrawbackclaim_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(CustomsTradeValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(CustomsTradeValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(CustomsTradeValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
