"""Unit tests for notification_engine business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.notification_engine.validators import NotificationEngineValidator


class TestNotificationEngineValidator(unittest.TestCase):
    """Verify domain validation rules across notification_engine entities."""

    VALIDATOR_METHODS = ["validate_notificationtemplate_record", "validate_dispatchmessagequeue_record", "validate_deliveryattemptlog_record", "validate_userchannelpreference_record", "validate_emailtransportconfig_record", "validate_smsgatewayprovider_record", "validate_pushnotificationtoken_record", "validate_inappnotificationfeed_record", "validate_webhookdispatchtarget_record", "validate_notificationcategorygroup_record", "validate_ratelimitthrottlerule_record", "validate_optoutsubscriptionlist_record", "validate_templatelocalizationitem_record", "validate_digestaggregationschedule_record", "validate_bouncefailurereport_record", "validate_engagementclicktracker_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(NotificationEngineValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(NotificationEngineValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(NotificationEngineValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
