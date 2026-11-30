"""Unit tests for warehouse_management business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.warehouse_management.validators import WarehouseManagementValidator


class TestWarehouseManagementValidator(unittest.TestCase):
    """Verify domain validation rules across warehouse_management entities."""

    VALIDATOR_METHODS = ["validate_warehousezone_record", "validate_storageaisle_record", "validate_rackbinlocation_record", "validate_stockpallet_record", "validate_wavepickingplan_record", "validate_putawaytask_record", "validate_cyclecountsheet_record", "validate_bintransferorder_record", "validate_crossdockroute_record", "validate_lpntag_record", "validate_packagingstation_record", "validate_dockdoorassignment_record", "validate_kittingorder_record", "validate_dekittingjob_record", "validate_hazardclassification_record", "validate_templogrecord_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(WarehouseManagementValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(WarehouseManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(WarehouseManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
