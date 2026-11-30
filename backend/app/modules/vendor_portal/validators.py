"""
Supplier Collaboration & Vendor Portal - Enterprise Business Rule Validators
"""
import re
from typing import Optional, List, Dict, Any, Tuple

class VendorPortalValidator:
    """Validation engine ensuring compliance with business integrity constraints."""

    @staticmethod
    def validate_vendorportaluser_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate VendorPortalUser domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_suppliercompanyprofile_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate SupplierCompanyProfile domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_poacknowledgement_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate POAcknowledgement domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_advanceshippingnotice_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate AdvanceShippingNotice domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_supplierinvoicesubmission_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate SupplierInvoiceSubmission domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_debitnoteclaim_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate DebitNoteClaim domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_paymentstatusquery_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate PaymentStatusQuery domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_qualityrejectionfeedback_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate QualityRejectionFeedback domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_vendordocumentsubmission_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate VendorDocumentSubmission domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_compliancecheckacknowledgement_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate ComplianceCheckAcknowledgement domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_supplierscorecardview_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate SupplierScorecardView domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_rfqresponsebid_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate RFQResponseBid domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_cataloguepriceupdate_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate CataloguePriceUpdate domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_vendorcontactdirectory_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate VendorContactDirectory domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_supplierannouncementnotice_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate SupplierAnnouncementNotice domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

    @staticmethod
    def validate_bankdetailverification_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate BankDetailVerification domain constraints, returning validation flag and error messages."""
        errors = []
        code = payload.get("code", "")
        if not code or len(code.strip()) < 2:
            errors.append("Field 'code' must be at least 2 characters")
        elif not re.match(r"^[A-Z0-9_\-]+$", code):
            errors.append("Field 'code' must contain only uppercase alphanumeric characters, dashes, or underscores")
        title = payload.get("title", "")
        if not title or len(title.strip()) < 3:
            errors.append("Field 'title' must be at least 3 characters")
        amount = payload.get("amount", 0.0)
        if amount is not None and amount < 0:
            errors.append("Field 'amount' cannot be negative")
        quantity = payload.get("quantity", 0.0)
        if quantity is not None and quantity < 0:
            errors.append("Field 'quantity' cannot be negative")
        return len(errors) == 0, errors

