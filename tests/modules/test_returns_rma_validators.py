"""Unit tests for returns_rma business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.returns_rma.validators import ReturnsRmaValidator


class TestReturnsRmaValidator(unittest.TestCase):
    """Verify domain validation rules across returns_rma entities."""

    VALIDATOR_METHODS = ["validate_returnmerchandiseauth_record", "validate_receivinginspectionqa_record", "validate_restockingfeerule_record", "validate_customerrefundcreditnote_record", "validate_quarantinedisposition_record", "validate_warrantyverification_record", "validate_refurbishmentworkorder_record", "validate_scrapauthorization_record", "validate_carrierreturnwaybill_record", "validate_customerreturnreason_record", "validate_replacementshipment_record", "validate_returnanalyticsmetric_record", "validate_vendorchargebackclaim_record", "validate_packagingconditionlog_record", "validate_returnpolicyrule_record", "validate_depotrepairstatus_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(ReturnsRmaValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(ReturnsRmaValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(ReturnsRmaValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
