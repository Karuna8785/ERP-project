"""Unit tests for fleet_management business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.fleet_management.validators import FleetManagementValidator


class TestFleetManagementValidator(unittest.TestCase):
    """Verify domain validation rules across fleet_management entities."""

    VALIDATOR_METHODS = ["validate_fleetvehicle_record", "validate_driverprofile_record", "validate_vehicletelematicslog_record", "validate_odometerreading_record", "validate_fuelconsumptionlog_record", "validate_fleetserviceschedule_record", "validate_repairworkorder_record", "validate_tirewearlog_record", "validate_inspectionpretrip_record", "validate_routeoptimizationrun_record", "validate_geofencezone_record", "validate_speedingviolation_record", "validate_accidentreport_record", "validate_fleetinsuranceclaim_record", "validate_permitlicenserenewal_record", "validate_depotstation_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(FleetManagementValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(FleetManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(FleetManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
