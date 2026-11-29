"""Unit tests for field_service business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.field_service.validators import FieldServiceValidator


class TestFieldServiceValidator(unittest.TestCase):
    """Verify domain validation rules across field_service entities."""

    VALIDATOR_METHODS = ["validate_serviceworkorder_record", "validate_technicianprofile_record", "validate_skillcertification_record", "validate_dispatchassignment_record", "validate_routewayfinding_record", "validate_partsrequirement_record", "validate_vaninventorystock_record", "validate_servicereportsignature_record", "validate_customerfeedbackrating_record", "validate_emergencycallout_record", "validate_maintenancechecklist_record", "validate_warrantyentitlement_record", "validate_servicelevelbreachalert_record", "validate_timeonsitelog_record", "validate_equipmentassethistory_record", "validate_fieldexpenseclaim_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(FieldServiceValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(FieldServiceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(FieldServiceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
