"""Unit tests for audit_governance business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.audit_governance.validators import AuditGovernanceValidator


class TestAuditGovernanceValidator(unittest.TestCase):
    """Verify domain validation rules across audit_governance entities."""

    VALIDATOR_METHODS = ["validate_segregationofdutiesrule_record", "validate_sodviolationdetection_record", "validate_userrolematrix_record", "validate_permissionentitlement_record", "validate_periodicaccessreviewcampaign_record", "validate_privilegedaccessrequest_record", "validate_emergencyfirefighteraccess_record", "validate_immutablesystemauditlog_record", "validate_datachangecaptureevent_record", "validate_securitypolicydefinition_record", "validate_sessionauthenticationlog_record", "validate_databasequeryauditlog_record", "validate_exportactivitylog_record", "validate_adminactionlog_record", "validate_certificationsignoff_record", "validate_complianceexceptionwaiver_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(AuditGovernanceValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(AuditGovernanceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(AuditGovernanceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
