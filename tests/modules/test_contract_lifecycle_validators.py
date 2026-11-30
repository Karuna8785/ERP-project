"""Unit tests for contract_lifecycle business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.contract_lifecycle.validators import ContractLifecycleValidator


class TestContractLifecycleValidator(unittest.TestCase):
    """Verify domain validation rules across contract_lifecycle entities."""

    VALIDATOR_METHODS = ["validate_masterserviceagreement_record", "validate_nondisclosureagreement_record", "validate_statementofwork_record", "validate_contractamendment_record", "validate_clauselibraryitem_record", "validate_contractobligation_record", "validate_milestonepaymentterm_record", "validate_renewalnoticeevent_record", "validate_contractriskassessment_record", "validate_legalredlineversion_record", "validate_signatoryapprovalmatrix_record", "validate_terminationnotice_record", "validate_slacompliancecheck_record", "validate_contractrepositoryindex_record", "validate_vendorcontractlink_record", "validate_customercontractlink_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(ContractLifecycleValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(ContractLifecycleValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(ContractLifecycleValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
