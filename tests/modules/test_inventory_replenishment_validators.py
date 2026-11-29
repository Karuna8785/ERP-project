"""Unit tests for inventory_replenishment business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.inventory_replenishment.validators import InventoryReplenishmentValidator


class TestInventoryReplenishmentValidator(unittest.TestCase):
    """Verify domain validation rules across inventory_replenishment entities."""

    VALIDATOR_METHODS = ["validate_replenishmentpolicy_record", "validate_economicorderquantity_record", "validate_reorderpointrule_record", "validate_safetystockcalculation_record", "validate_velocityclassificationabc_record", "validate_supplierleadtimeprofile_record", "validate_transferreplenishmentorder_record", "validate_stockoutalertnotice_record", "validate_excessinventoryflag_record", "validate_seasonaldemandfactor_record", "validate_bufferstockreserve_record", "validate_vendormanagedinventory_record", "validate_backorderpriorityqueue_record", "validate_multiechelonnetwork_record", "validate_replenishmentrunlog_record", "validate_servicelevelgoal_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(InventoryReplenishmentValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(InventoryReplenishmentValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(InventoryReplenishmentValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
