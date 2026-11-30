"""Unit tests for service_catalog business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.service_catalog.validators import ServiceCatalogValidator


class TestServiceCatalogValidator(unittest.TestCase):
    """Verify domain validation rules across service_catalog entities."""

    VALIDATOR_METHODS = ["validate_servicecatalogitem_record", "validate_servicecategorygroup_record", "validate_serviceorderrequest_record", "validate_approvalhierarchypath_record", "validate_fulfillmenttaskstep_record", "validate_slacommitmenttarget_record", "validate_hardwareprovisioningorder_record", "validate_softwarelicenserequest_record", "validate_cloudresourcequota_record", "validate_employeeaccessrequest_record", "validate_costcenterchargeback_record", "validate_servicedeskticketlink_record", "validate_catalogitemdependency_record", "validate_userentitlementrule_record", "validate_requestsatisfactionscore_record", "validate_recurringserviceorder_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(ServiceCatalogValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(ServiceCatalogValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(ServiceCatalogValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
