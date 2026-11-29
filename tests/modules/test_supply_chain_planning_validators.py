"""Unit tests for supply_chain_planning business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.supply_chain_planning.validators import SupplyChainPlanningValidator


class TestSupplyChainPlanningValidator(unittest.TestCase):
    """Verify domain validation rules across supply_chain_planning entities."""

    VALIDATOR_METHODS = ["validate_demandforecastplan_record", "validate_supplyconstraintmodel_record", "validate_safetystockthreshold_record", "validate_productioncapacitylimit_record", "validate_leadtimevariability_record", "validate_materialrequirementplan_record", "validate_distributionplan_record", "validate_stockallocationrule_record", "validate_suppliercommitment_record", "validate_forecastaccuracymetric_record", "validate_inventorybufferzone_record", "validate_masterproductionschedule_record", "validate_bottleneckworkstation_record", "validate_scenariocomparison_record", "validate_expeditedshipmentorder_record", "validate_executivesopconsensus_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(SupplyChainPlanningValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(SupplyChainPlanningValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(SupplyChainPlanningValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
