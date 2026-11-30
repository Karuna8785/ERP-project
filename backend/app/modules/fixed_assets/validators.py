"""
Enterprise Fixed Asset Management - Enterprise Business Rule Validators
"""
import re
from typing import Optional, List, Dict, Any, Tuple

class FixedAssetsValidator:
    """Validation engine ensuring compliance with business integrity constraints."""

    @staticmethod
    def validate_assetmaster_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate AssetMaster domain constraints, returning validation flag and error messages."""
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
    def validate_assetcategory_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate AssetCategory domain constraints, returning validation flag and error messages."""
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
    def validate_depreciationschedule_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate DepreciationSchedule domain constraints, returning validation flag and error messages."""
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
    def validate_depreciationrun_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate DepreciationRun domain constraints, returning validation flag and error messages."""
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
    def validate_assetrevaluation_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate AssetRevaluation domain constraints, returning validation flag and error messages."""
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
    def validate_assetimpairment_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate AssetImpairment domain constraints, returning validation flag and error messages."""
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
    def validate_maintenanceschedule_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate MaintenanceSchedule domain constraints, returning validation flag and error messages."""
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
    def validate_workorderasset_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate WorkOrderAsset domain constraints, returning validation flag and error messages."""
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
    def validate_assetdisposal_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate AssetDisposal domain constraints, returning validation flag and error messages."""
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
    def validate_assettransferlog_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate AssetTransferLog domain constraints, returning validation flag and error messages."""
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
    def validate_physicalverification_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate PhysicalVerification domain constraints, returning validation flag and error messages."""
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
    def validate_warrantyagreement_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate WarrantyAgreement domain constraints, returning validation flag and error messages."""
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
    def validate_insurancepolicy_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate InsurancePolicy domain constraints, returning validation flag and error messages."""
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
    def validate_leaseschedule_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate LeaseSchedule domain constraints, returning validation flag and error messages."""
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
    def validate_componentasset_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate ComponentAsset domain constraints, returning validation flag and error messages."""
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
    def validate_disposalproceeds_record(payload: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate DisposalProceeds domain constraints, returning validation flag and error messages."""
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

