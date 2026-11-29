"""Unit tests for human_capital business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.human_capital.validators import HumanCapitalValidator


class TestHumanCapitalValidator(unittest.TestCase):
    """Verify domain validation rules across human_capital entities."""

    VALIDATOR_METHODS = ["validate_jobopening_record", "validate_candidateprofile_record", "validate_interviewschedule_record", "validate_offerletter_record", "validate_onboardingchecklist_record", "validate_employeetrainingcourse_record", "validate_certificationrecord_record", "validate_successionplan_record", "validate_performanceobjective_record", "validate_peerreviewfeedback_record", "validate_disciplinaryaction_record", "validate_healthsafetyincident_record", "validate_exitinterview_record", "validate_orghierarchynode_record", "validate_compensationband_record", "validate_employeesurvey_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(HumanCapitalValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(HumanCapitalValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(HumanCapitalValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
