"""Unit tests for tax_engine business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.tax_engine.validators import TaxEngineValidator


class TestTaxEngineValidator(unittest.TestCase):
    """Verify domain validation rules across tax_engine entities."""

    VALIDATOR_METHODS = ["validate_taxjurisdiction_record", "validate_taxrateschedule_record", "validate_taxexemptioncertificate_record", "validate_hsnsaccodemaster_record", "validate_crossbordertariffrule_record", "validate_reversechargeprovision_record", "validate_tdswithholdingcategory_record", "validate_taxinvoiceheader_record", "validate_taxinvoicelineitem_record", "validate_inputtaxcreditledger_record", "validate_monthlytaxreturngstr_record", "validate_annualtaxreconciliation_record", "validate_taxaudittrail_record", "validate_ewaybillrecord_record", "validate_einvoiceirnregistry_record", "validate_taxpenaltynotice_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(TaxEngineValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(TaxEngineValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(TaxEngineValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
