"""Validation rules for extracted pricing request fields."""
from __future__ import annotations
from datetime import datetime
from typing import Any
from .config import REQUIRED_FIELDS

def validate_required_fields(fields: dict[str, Any]) -> list[str]:
    return [f for f in REQUIRED_FIELDS if f not in fields or fields[f] in [None, ""]]

def validate_dates(fields: dict[str, Any]) -> list[str]:
    warnings = []
    start, end = fields.get("start_date"), fields.get("end_date")
    if not start or not end: return warnings
    try:
        sd, ed = datetime.strptime(start, "%Y-%m-%d"), datetime.strptime(end, "%Y-%m-%d")
        if ed < sd: warnings.append("End date occurs before start date.")
    except ValueError:
        warnings.append("Date fields must use YYYY-MM-DD format.")
    return warnings

def validate_numeric_fields(fields: dict[str, Any]) -> list[str]:
    warnings = []
    for f in ["frontline_ptr", "promotion_ptr", "quantity_demand", "rebate_support"]:
        v = fields.get(f)
        if v is not None and v < 0: warnings.append(f"{f} cannot be negative.")
    if fields.get("promotion_ptr") and fields.get("frontline_ptr") and fields["promotion_ptr"] > fields["frontline_ptr"]:
        warnings.append("Promotion PTR is greater than frontline PTR; review required.")
    return warnings

def validate_pricing_request(fields: dict[str, Any]) -> dict[str, Any]:
    missing = validate_required_fields(fields)
    warnings = validate_dates(fields) + validate_numeric_fields(fields)
    return {"is_valid": not missing and not warnings, "missing_fields": missing, "warnings": warnings, "message": "Validation complete."}
