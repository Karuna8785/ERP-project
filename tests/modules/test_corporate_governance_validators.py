"""Unit tests for corporate_governance business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.corporate_governance.validators import CorporateGovernanceValidator


class TestCorporateGovernanceValidator(unittest.TestCase):
    """Verify domain validation rules across corporate_governance entities."""

    VALIDATOR_METHODS = ["validate_boardresolutionvote_record", "validate_shareholderproxyfiling_record", "validate_committeemeetingcharter_record", "validate_directorfiduciaryduty_record", "validate_annualgeneralmeetingnotice_record", "validate_executivesuccessionmatrix_record", "validate_statutoryfilingdisclosure_record", "validate_conflictofinterestdeclaration_record", "validate_shareholderproposalentry_record", "validate_minutesofmeetingdoc_record", "validate_boardmemberevaluation_record", "validate_delegationofauthorityrule_record", "validate_whistleblowertriagecase_record", "validate_fiduciaryriskassessment_record", "validate_investorrelationsrelease_record", "validate_corporatesealregister_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(CorporateGovernanceValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(CorporateGovernanceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(CorporateGovernanceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
