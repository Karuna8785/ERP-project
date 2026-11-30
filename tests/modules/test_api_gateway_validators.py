"""Unit tests for api_gateway business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.api_gateway.validators import ApiGatewayValidator


class TestApiGatewayValidator(unittest.TestCase):
    """Verify domain validation rules across api_gateway entities."""

    VALIDATOR_METHODS = ["validate_apiendpointdefinition_record", "validate_apiconsumerapplication_record", "validate_apikeycredential_record", "validate_ratelimitquotarule_record", "validate_oauthscopepermission_record", "validate_webhooksubscriptiontarget_record", "validate_payloadtransformationmap_record", "validate_gatewaytrafficmetric_record", "validate_securityfirewallrule_record", "validate_ipallowlistentry_record", "validate_circuitbreakerstate_record", "validate_apiversionrelease_record", "validate_requestresponseauditlog_record", "validate_mockresponsetemplate_record", "validate_integrationconnector_record", "validate_servicemeshproxy_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(ApiGatewayValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(ApiGatewayValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(ApiGatewayValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
