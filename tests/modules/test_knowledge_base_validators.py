"""Unit tests for knowledge_base business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.knowledge_base.validators import KnowledgeBaseValidator


class TestKnowledgeBaseValidator(unittest.TestCase):
    """Verify domain validation rules across knowledge_base entities."""

    VALIDATOR_METHODS = ["validate_knowledgebasearticle_record", "validate_standardoperatingprocedure_record", "validate_knowledgecategorytopic_record", "validate_contentreviewworkflow_record", "validate_articlefeedbackvote_record", "validate_searchqueryanalytics_record", "validate_technicalfaqitem_record", "validate_troubleshootingguide_record", "validate_translationlocalization_record", "validate_articleattachmentfile_record", "validate_internalwikipage_record", "validate_knowledgegraphnode_record", "validate_revisionhistorylog_record", "validate_expertauthordirectory_record", "validate_deprecatednotice_record", "validate_accessvisibilitytier_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(KnowledgeBaseValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(KnowledgeBaseValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(KnowledgeBaseValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
