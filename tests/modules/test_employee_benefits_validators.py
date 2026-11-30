"""Unit tests for employee_benefits business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.employee_benefits.validators import EmployeeBenefitsValidator


class TestEmployeeBenefitsValidator(unittest.TestCase):
    """Verify domain validation rules across employee_benefits entities."""

    VALIDATOR_METHODS = ["validate_benefitplandefinition_record", "validate_employeeenrollmentrecord_record", "validate_healthinsurancepolicy_record", "validate_retirementpensionfund_record", "validate_wellnessreimbursement_record", "validate_lifeinsurancecoverage_record", "validate_flexiblespendingaccount_record", "validate_dependentbeneficiary_record", "validate_benefitclaimsubmission_record", "validate_deductionpayrollmap_record", "validate_openenrollmentwindow_record", "validate_carrierbillingreconcile_record", "validate_cobracontinuationlog_record", "validate_employeeassistanceprog_record", "validate_voluntarybenefitoption_record", "validate_benefitcostanalytics_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(EmployeeBenefitsValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(EmployeeBenefitsValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(EmployeeBenefitsValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
