"""Unit tests for project_management business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.project_management.validators import ProjectManagementValidator


class TestProjectManagementValidator(unittest.TestCase):
    """Verify domain validation rules across project_management entities."""

    VALIDATOR_METHODS = ["validate_projectcharter_record", "validate_wbsphase_record", "validate_milestonedeliverable_record", "validate_projecttask_record", "validate_resourceallocation_record", "validate_timesheetlog_record", "validate_expensereimbursement_record", "validate_projectbudget_record", "validate_earnedvaluesnapshot_record", "validate_changeorderrequest_record", "validate_projectrisklog_record", "validate_stakeholderregister_record", "validate_milestonebillinginvoice_record", "validate_vendorsubcontract_record", "validate_statusreport_record", "validate_projectclosurereview_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(ProjectManagementValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(ProjectManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(ProjectManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
