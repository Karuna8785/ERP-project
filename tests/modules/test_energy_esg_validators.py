"""Unit tests for energy_esg business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.energy_esg.validators import EnergyEsgValidator


class TestEnergyEsgValidator(unittest.TestCase):
    """Verify domain validation rules across energy_esg entities."""

    VALIDATOR_METHODS = ["validate_energymeterlog_record", "validate_carbonemissionrecord_record", "validate_renewablecredit_record", "validate_waterconsumptionlog_record", "validate_wastedisposalmanifest_record", "validate_hazardousmaterialtrack_record", "validate_esgcompliancemetric_record", "validate_sustainabilityinitiative_record", "validate_greenhousegasscope1_record", "validate_greenhousegasscope2_record", "validate_greenhousegasscope3_record", "validate_energyauditreport_record", "validate_vendoresgscorecard_record", "validate_regulatorycarbonfiling_record", "validate_offsetcertificate_record", "validate_communityimpactproject_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(EnergyEsgValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(EnergyEsgValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(EnergyEsgValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
