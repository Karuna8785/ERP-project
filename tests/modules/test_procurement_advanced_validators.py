"""Unit tests for procurement_advanced business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.procurement_advanced.validators import ProcurementAdvancedValidator


class TestProcurementAdvancedValidator(unittest.TestCase):
    """Verify domain validation rules across procurement_advanced entities."""

    VALIDATOR_METHODS = ["validate_sourcingrequest_record", "validate_vendorquote_record", "validate_bidcomparison_record", "validate_contractagreement_record", "validate_purchaserequisition_record", "validate_blanketpo_record", "validate_vendorscorecard_record", "validate_spendcategory_record", "validate_procurementpolicy_record", "validate_catalogitem_record", "validate_suppliertier_record", "validate_rebateprogram_record", "validate_freightrateagreement_record", "validate_importpermit_record", "validate_purchasereturn_record", "validate_paymentschedule_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(ProcurementAdvancedValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(ProcurementAdvancedValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(ProcurementAdvancedValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
