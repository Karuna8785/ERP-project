"""Unit tests for document_management business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.document_management.validators import DocumentManagementValidator


class TestDocumentManagementValidator(unittest.TestCase):
    """Verify domain validation rules across document_management entities."""

    VALIDATOR_METHODS = ["validate_documentfolder_record", "validate_documentfile_record", "validate_documentversion_record", "validate_documentmetadataschema_record", "validate_accesscontrolacl_record", "validate_documenttagtaxonomy_record", "validate_ocrtextextraction_record", "validate_documentsignaturerequest_record", "validate_auditlogdocument_record", "validate_retentionschedulepolicy_record", "validate_legalholdnotice_record", "validate_archivalvault_record", "validate_documentsharelink_record", "validate_watermarktemplate_record", "validate_approvalsignoffflow_record", "validate_batchscanningjob_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(DocumentManagementValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(DocumentManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(DocumentManagementValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
