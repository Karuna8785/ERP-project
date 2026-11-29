"""Unit tests for data_pipeline business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.data_pipeline.validators import DataPipelineValidator


class TestDataPipelineValidator(unittest.TestCase):
    """Verify domain validation rules across data_pipeline entities."""

    VALIDATOR_METHODS = ["validate_datapipelinedefinition_record", "validate_etljobexecutionrun_record", "validate_datasourceconnection_record", "validate_datasinkdestination_record", "validate_schemaregistrycontract_record", "validate_partitioningstrategyrule_record", "validate_dataqualitycheckrule_record", "validate_transformationdataflow_record", "validate_incrementalsyncwatermark_record", "validate_pipelinealertnotification_record", "validate_datalakestoragebucket_record", "validate_columnmaskingpolicy_record", "validate_datalineageedge_record", "validate_backfillexecutionjob_record", "validate_pipelinethroughputmetric_record", "validate_streamingtopicoffset_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(DataPipelineValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(DataPipelineValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(DataPipelineValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
