"""Unit tests for risk_management business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.risk_management.validators import RiskManagementValidator


class TestRiskManagementValidator(unittest.TestCase):
    """Verify domain validation rules across risk_management entities."""

    VALIDATOR_METHODS = ["validate_riskcategorydefinition_record", "validate_riskregisteritem_record", "validate_riskassessmentscore_record", "validate_keyriskindicator_record", "validate_krithresholdalert_record", "validate_riskmitigationstrategy_record", "validate_actionownerassignment_record", "validate_scenariostresstest_record", "validate_losseventincident_record", "validate_businesscontinuityplan_record", "validate_disasterrecoveryscenario_record", "validate_residualriskevaluation_record", "validate_riskappetitestatement_record", "validate_insurancecoveragelink_record", "validate_riskcommitteereport_record", "validate_auditrecommendation_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(RiskManagementValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(RiskManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(RiskManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
