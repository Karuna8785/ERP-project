"""Unit tests for financial_consolidation business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.financial_consolidation.validators import FinancialConsolidationValidator


class TestFinancialConsolidationValidator(unittest.TestCase):
    """Verify domain validation rules across financial_consolidation entities."""

    VALIDATOR_METHODS = ["validate_consolidationentitygroup_record", "validate_intercompanyeliminationentry_record", "validate_consolidatedtrialbalance_record", "validate_currencytranslationrate_record", "validate_minorityinterestshare_record", "validate_jointventureequityshare_record", "validate_financialadjustmentvoucher_record", "validate_goodwillimpairmentschedule_record", "validate_segmentalreportingunit_record", "validate_consolidatedcashflow_record", "validate_statutorybalancesheet_record", "validate_consolidatedincomestatement_record", "validate_audittrailelimination_record", "validate_taxprovisioningconsolidated_record", "validate_financialclosingchecklist_record", "validate_executiveboardfinancialreport_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(FinancialConsolidationValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(FinancialConsolidationValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(FinancialConsolidationValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
