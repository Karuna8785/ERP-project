"""Unit tests for asset_maintenance business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.asset_maintenance.validators import AssetMaintenanceValidator


class TestAssetMaintenanceValidator(unittest.TestCase):
    """Verify domain validation rules across asset_maintenance entities."""

    VALIDATOR_METHODS = ["validate_maintenanceworkorder_record", "validate_preventiveplan_record", "validate_assetmeterreading_record", "validate_equipmentfailurelog_record", "validate_sparepartinventory_record", "validate_maintenancetechnician_record", "validate_toolcalibrationlog_record", "validate_downtimeincident_record", "validate_lubricationroute_record", "validate_safetyworkpermit_record", "validate_vibrationanalysis_record", "validate_thermalinspection_record", "validate_workorderfeedback_record", "validate_vendorservicecontract_record", "validate_equipmentbillofmaterial_record", "validate_maintenancekpi_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(AssetMaintenanceValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(AssetMaintenanceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(AssetMaintenanceValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
