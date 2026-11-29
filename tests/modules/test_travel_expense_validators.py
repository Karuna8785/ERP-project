"""Unit tests for travel_expense business rule validators."""

import os
import sys
import unittest

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.modules.travel_expense.validators import TravelExpenseValidator


class TestTravelExpenseValidator(unittest.TestCase):
    """Verify domain validation rules across travel_expense entities."""

    VALIDATOR_METHODS = ["validate_travelauthorizationrequest_record", "validate_flightreservationbooking_record", "validate_hotelaccommodationrecord_record", "validate_expensereportvoucher_record", "validate_perdiemallowancerate_record", "validate_corporatecreditcardfeed_record", "validate_receiptocrscan_record", "validate_mileagereimbursement_record", "validate_travelpolicyrule_record", "validate_foreigncurrencyreceipt_record", "validate_cashadvancerequest_record", "validate_expenseapprovalflow_record", "validate_nonreimbursableitem_record", "validate_travelriskassessment_record", "validate_preferredvendorhotel_record", "validate_spendauditanomaly_record"]

    def test_valid_payloads_pass(self):
        payload = {
            "code": "ENT-1001",
            "title": "Valid Enterprise Record",
            "amount": 1500.0,
            "quantity": 10.0,
        }
        for method_name in self.VALIDATOR_METHODS:
            ok, errors = getattr(TravelExpenseValidator, method_name)(payload)
            self.assertTrue(ok, f"{method_name} failed unexpectedly: {errors}")
            self.assertEqual(errors, [])

    def test_invalid_code_rejected(self):
        method = getattr(TravelExpenseValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "a", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok)
        self.assertTrue(any("code" in err for err in errors))

        ok_lower, errors_lower = method({"code": "abc-1", "title": "Valid Title", "amount": 10.0, "quantity": 1.0})
        self.assertFalse(ok_lower)
        self.assertTrue(any("uppercase" in err for err in errors_lower))

    def test_invalid_title_and_negative_values_rejected(self):
        method = getattr(TravelExpenseValidator, self.VALIDATOR_METHODS[0])
        ok, errors = method({"code": "ENT-2002", "title": "No", "amount": -5.0, "quantity": -1.0})
        self.assertFalse(ok)
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
