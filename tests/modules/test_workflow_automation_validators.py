"""Unit tests for workflow_automation business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.workflow_automation.validators import WorkflowAutomationValidator


class TestWorkflowAutomationValidator(unittest.TestCase):
    """Verify domain validation rules across workflow_automation entities."""

    VALIDATOR_METHODS = ["validate_processdefinition_record", "validate_processinstance_record", "validate_activitytaskinstance_record", "validate_executiontoken_record", "validate_gatewayconditiondecision_record", "validate_timereventsubscription_record", "validate_usertaskassignment_record", "validate_escalationtriggerrule_record", "validate_variablescopestorage_record", "validate_processhistoryaudit_record", "validate_messagecatchevent_record", "validate_signalthrowevent_record", "validate_subprocessscope_record", "validate_compensationhandler_record", "validate_processmetricsanalytics_record", "validate_deploymentpackage_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(WorkflowAutomationValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(WorkflowAutomationValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(WorkflowAutomationValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
