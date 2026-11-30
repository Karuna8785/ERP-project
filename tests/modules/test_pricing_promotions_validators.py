"""Unit tests for pricing_promotions business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.pricing_promotions.validators import PricingPromotionsValidator


class TestPricingPromotionsValidator(unittest.TestCase):
    """Verify domain validation rules across pricing_promotions entities."""

    VALIDATOR_METHODS = ["validate_pricelistmaster_record", "validate_tieredvolumediscount_record", "validate_promotionalcampaign_record", "validate_customerrebateagreement_record", "validate_couponcoderegistry_record", "validate_competitorpricemonitor_record", "validate_marginfloorthreshold_record", "validate_currencyexchangeraterule_record", "validate_dynamicsurgemultiplier_record", "validate_bundlepackagerule_record", "validate_channelpriceoverride_record", "validate_pricechangeapproval_record", "validate_promotionalperformance_record", "validate_markdownschedule_record", "validate_loyaltypointsrule_record", "validate_priceexceptionaudit_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(PricingPromotionsValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(PricingPromotionsValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(PricingPromotionsValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
