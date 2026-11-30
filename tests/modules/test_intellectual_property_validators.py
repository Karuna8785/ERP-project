"""Unit tests for intellectual_property business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.intellectual_property.validators import IntellectualPropertyValidator


class TestIntellectualPropertyValidator(unittest.TestCase):
    """Verify domain validation rules across intellectual_property entities."""

    VALIDATOR_METHODS = ["validate_patentapplication_record", "validate_trademarkregistration_record", "validate_copyrightfiling_record", "validate_tradesecretinventory_record", "validate_inventiondisclosure_record", "validate_patentofficeaction_record", "validate_iproyaltyagreement_record", "validate_licensegrantright_record", "validate_priorartsearch_record", "validate_infringementmonitoring_record", "validate_externalpatentcounsel_record", "validate_annuityfeeschedule_record", "validate_jointdevelopmentpact_record", "validate_patentfamilymapping_record", "validate_commercialvaluation_record", "validate_technologytransfer_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(IntellectualPropertyValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(IntellectualPropertyValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(IntellectualPropertyValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
