"""Unit tests for identity_access business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.identity_access.validators import IdentityAccessValidator


class TestIdentityAccessValidator(unittest.TestCase):
    """Verify domain validation rules across identity_access entities."""

    VALIDATOR_METHODS = ["validate_useridentityprofile_record", "validate_directoryservicegroup_record", "validate_ssoidentityprovider_record", "validate_samlmetadataconfig_record", "validate_scimprovisioningrule_record", "validate_mfatokendevice_record", "validate_passwordpolicyrule_record", "validate_sessiontokenregistry_record", "validate_roleassignmentscope_record", "validate_emergencyaccountbreakglass_record", "validate_oauthclientapplication_record", "validate_userconsentrecord_record", "validate_accessreviewattestation_record", "validate_authenticationauditlog_record", "validate_securitykeywebauthn_record", "validate_tenantdomainmapping_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(IdentityAccessValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(IdentityAccessValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(IdentityAccessValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
