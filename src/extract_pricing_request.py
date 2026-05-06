"""Extract structured pricing fields from a mock supplier email."""
from __future__ import annotations
import re
from pathlib import Path
from typing import Any
FIELD_PATTERNS = {
    "supplier": r"Supplier:\s*(.+)", "market": r"Market:\s*(.+)", "product": r"Product:\s*(.+)", "product_id": r"Product ID:\s*(.+)", "promotion_type": r"Promotion Type:\s*(.+)", "frontline_ptr": r"Frontline PTR:\s*([0-9.]+)", "promotion_ptr": r"Promotion PTR:\s*([0-9.]+)", "quantity_demand": r"Quantity Demand:\s*([0-9]+)", "start_date": r"Start Date:\s*([0-9]{4}-[0-9]{2}-[0-9]{2})", "end_date": r"End Date:\s*([0-9]{4}-[0-9]{2}-[0-9]{2})", "rebate_support": r"Rebate Support:\s*([0-9.]+)"
}
def _convert_value(field: str, value: str) -> Any:
    value = value.strip()
    if field in {"frontline_ptr", "promotion_ptr", "rebate_support"}: return float(value)
    if field == "quantity_demand": return int(value)
    return value
def extract_pricing_fields(email_text: str) -> dict[str, Any]:
    extracted = {}
    for field, pattern in FIELD_PATTERNS.items():
        match = re.search(pattern, email_text, flags=re.IGNORECASE)
        if match: extracted[field] = _convert_value(field, match.group(1))
    return extracted
def load_email(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")
