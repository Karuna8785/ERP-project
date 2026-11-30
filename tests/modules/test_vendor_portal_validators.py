"""Unit tests for vendor_portal business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.vendor_portal.validators import VendorPortalValidator


class TestVendorPortalValidator(unittest.TestCase):
    """Verify domain validation rules across vendor_portal entities."""

    VALIDATOR_METHODS = ["validate_vendorportaluser_record", "validate_suppliercompanyprofile_record", "validate_poacknowledgement_record", "validate_advanceshippingnotice_record", "validate_supplierinvoicesubmission_record", "validate_debitnoteclaim_record", "validate_paymentstatusquery_record", "validate_qualityrejectionfeedback_record", "validate_vendordocumentsubmission_record", "validate_compliancecheckacknowledgement_record", "validate_supplierscorecardview_record", "validate_rfqresponsebid_record", "validate_cataloguepriceupdate_record", "validate_vendorcontactdirectory_record", "validate_supplierannouncementnotice_record", "validate_bankdetailverification_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(VendorPortalValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(VendorPortalValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(VendorPortalValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
