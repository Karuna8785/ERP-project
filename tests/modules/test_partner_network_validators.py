"""Unit tests for partner_network business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.partner_network.validators import PartnerNetworkValidator


class TestPartnerNetworkValidator(unittest.TestCase):
    """Verify domain validation rules across partner_network entities."""

    VALIDATOR_METHODS = ["validate_channelpartnerprofile_record", "validate_partnertierlevel_record", "validate_dealregistrationlead_record", "validate_mdfmarketfundrequest_record", "validate_comarketingcampaign_record", "validate_partnercommissionpayout_record", "validate_certificationcredential_record", "validate_partnersalesgoal_record", "validate_reselleragreementcontract_record", "validate_leaddistributionrule_record", "validate_partnerportalcredential_record", "validate_channelconflictdispute_record", "validate_territorypartnerexclusivity_record", "validate_partnertrainingprogress_record", "validate_jointsolutionlisting_record", "validate_channelrevenueforecast_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(PartnerNetworkValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(PartnerNetworkValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(PartnerNetworkValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
