"""Unit tests for customer_success business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.customer_success.validators import CustomerSuccessValidator


class TestCustomerSuccessValidator(unittest.TestCase):
    """Verify domain validation rules across customer_success entities."""

    VALIDATOR_METHODS = ["validate_customerhealthscore_record", "validate_onboardingmilestoneplan_record", "validate_quarterlybusinessreview_record", "validate_npsfeedbacksurvey_record", "validate_churnearlywarningsignal_record", "validate_accountexpansiondeal_record", "validate_productadoptionmetric_record", "validate_customerjourneytouchpoint_record", "validate_supportescalationflag_record", "validate_successplanobjective_record", "validate_clientreferenceadvocate_record", "validate_renewalforecastpipeline_record", "validate_productusageanalytics_record", "validate_customerengagementscore_record", "validate_voiceofcustomerfeedback_record", "validate_successexecutiveassignment_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(CustomerSuccessValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(CustomerSuccessValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(CustomerSuccessValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
