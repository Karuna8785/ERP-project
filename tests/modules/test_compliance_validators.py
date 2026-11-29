"""Unit tests for compliance business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.compliance.validators import ComplianceValidator


class TestComplianceValidator(unittest.TestCase):
    """Verify domain validation rules across compliance entities."""

    VALIDATOR_METHODS = ["validate_auditfinding_record", "validate_riskregister_record", "validate_controlactivity_record", "validate_compliancepolicy_record", "validate_accessreview_record", "validate_dataretentionschedule_record", "validate_gdprrequest_record", "validate_soxcontrol_record", "validate_isorequirement_record", "validate_vendorassessment_record", "validate_policyacknowledgement_record", "validate_whistleblowerreport_record", "validate_securityincident_record", "validate_correctiveaction_record", "validate_evidenceattachment_record", "validate_regulatoryfiling_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(ComplianceValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(ComplianceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(ComplianceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
