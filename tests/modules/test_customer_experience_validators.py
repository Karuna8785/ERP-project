"""Unit tests for customer_experience business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.customer_experience.validators import CustomerExperienceValidator


class TestCustomerExperienceValidator(unittest.TestCase):
    """Verify domain validation rules across customer_experience entities."""

    VALIDATOR_METHODS = ["validate_customerjourneymapstage_record", "validate_csatsurveysubmission_record", "validate_npsscorecardmetric_record", "validate_sentimentnlpanalysis_record", "validate_customereffortscoreces_record", "validate_voiceofcustomerfeedback_record", "validate_omnichanneltouchpointevent_record", "validate_customerchurnprediction_record", "validate_supportresolutiontimekpi_record", "validate_personalizationprofile_record", "validate_experiencegapincident_record", "validate_advocatereferralrecord_record", "validate_retentioncampaigntrigger_record", "validate_feedbackcategorizationrule_record", "validate_customerdelightaction_record", "validate_executivecxscorecard_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(CustomerExperienceValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(CustomerExperienceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(CustomerExperienceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
