"""Unit tests for strategic_intelligence business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.strategic_intelligence.validators import StrategicIntelligenceValidator


class TestStrategicIntelligenceValidator(unittest.TestCase):
    """Verify domain validation rules across strategic_intelligence entities."""

    VALIDATOR_METHODS = ["validate_marketresearchreport_record", "validate_competitorproductbenchmark_record", "validate_swotanalysismatrix_record", "validate_industrytrendsignal_record", "validate_patentlandscapestudy_record", "validate_pricingintelligencedata_record", "validate_customerwinlossinterview_record", "validate_marketshareestimate_record", "validate_strategicpartnershipopp_record", "validate_macroeconomicindicator_record", "validate_disruptivethreatalert_record", "validate_acquisitiontargetprofile_record", "validate_brandperceptionindex_record", "validate_valuechainmapping_record", "validate_scenariosimulationmodel_record", "validate_executivebriefingbrief_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(StrategicIntelligenceValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(StrategicIntelligenceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(StrategicIntelligenceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
