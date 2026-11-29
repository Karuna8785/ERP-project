"""Unit tests for system_telemetry business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.system_telemetry.validators import SystemTelemetryValidator


class TestSystemTelemetryValidator(unittest.TestCase):
    """Verify domain validation rules across system_telemetry entities."""

    VALIDATOR_METHODS = ["validate_servicehealthcheckprobe_record", "validate_apmmetrictimeseries_record", "validate_distributedtracespan_record", "validate_errorcrashreport_record", "validate_latencyslobudget_record", "validate_servernodetelemetry_record", "validate_databasepoolmetric_record", "validate_memoryheapsnapshot_record", "validate_alertescalationrule_record", "validate_incidentpostmortem_record", "validate_logstreamingsink_record", "validate_syntheticsmonitorjob_record", "validate_capacityplanningtrend_record", "validate_deploymentreleasemarker_record", "validate_telemetrydashboardwidget_record", "validate_anomalydetectionalert_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(SystemTelemetryValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(SystemTelemetryValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(SystemTelemetryValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
