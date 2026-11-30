"""
Field Service & Dispatch Automation - Enterprise Business Rule Validators
"""
import re
from typing import Optional, List, Dict, Any, Tuple

class FieldServiceValidator:
    """Validation engine ensuring compliance with business integrity constraints."""

    @staticmethod
    def validate_serviceworkorder_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate ServiceWorkOrder domain constraints, returning validation flag and error messages."""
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
    def validate_technicianprofile_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate TechnicianProfile domain constraints, returning validation flag and error messages."""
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
    def validate_skillcertification_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate SkillCertification domain constraints, returning validation flag and error messages."""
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
    def validate_dispatchassignment_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate DispatchAssignment domain constraints, returning validation flag and error messages."""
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
    def validate_routewayfinding_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate RouteWayfinding domain constraints, returning validation flag and error messages."""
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
    def validate_partsrequirement_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate PartsRequirement domain constraints, returning validation flag and error messages."""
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
    def validate_vaninventorystock_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate VanInventoryStock domain constraints, returning validation flag and error messages."""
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
    def validate_servicereportsignature_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate ServiceReportSignature domain constraints, returning validation flag and error messages."""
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
    def validate_customerfeedbackrating_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate CustomerFeedbackRating domain constraints, returning validation flag and error messages."""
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
    def validate_emergencycallout_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate EmergencyCallout domain constraints, returning validation flag and error messages."""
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
    def validate_maintenancechecklist_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate MaintenanceChecklist domain constraints, returning validation flag and error messages."""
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
    def validate_warrantyentitlement_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate WarrantyEntitlement domain constraints, returning validation flag and error messages."""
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
    def validate_servicelevelbreachalert_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate ServiceLevelBreachAlert domain constraints, returning validation flag and error messages."""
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
    def validate_timeonsitelog_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate TimeOnSiteLog domain constraints, returning validation flag and error messages."""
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
    def validate_equipmentassethistory_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate EquipmentAssetHistory domain constraints, returning validation flag and error messages."""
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
    def validate_fieldexpenseclaim_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate FieldExpenseClaim domain constraints, returning validation flag and error messages."""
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

