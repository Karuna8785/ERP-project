"""Unit tests for billing_subscriptions business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.billing_subscriptions.validators import BillingSubscriptionsValidator


class TestBillingSubscriptionsValidator(unittest.TestCase):
    """Verify domain validation rules across billing_subscriptions entities."""

    VALIDATOR_METHODS = ["validate_subscriptionplan_record", "validate_customersubscription_record", "validate_billingintervalschedule_record", "validate_meteredusageevent_record", "validate_invoicechargeitem_record", "validate_discountcoupon_record", "validate_paymentmethodprofile_record", "validate_dunningsequence_record", "validate_revenuecontractasc606_record", "validate_performanceobligation_record", "validate_deferredrevenueamortization_record", "validate_creditbalanceadjustment_record", "validate_churnnotice_record", "validate_usagetiertiering_record", "validate_taxjurisdictionrule_record", "validate_billingreconciliation_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(BillingSubscriptionsValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(BillingSubscriptionsValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(BillingSubscriptionsValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
