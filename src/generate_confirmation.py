"""Generate a supplier confirmation draft from validated pricing fields."""
from __future__ import annotations
from typing import Any

def generate_confirmation_message(fields: dict[str, Any]) -> str:
    return f"""Hello {fields.get('supplier', 'Supplier')},

We have received your pricing update request and extracted the following details for review:

Product: {fields.get('product', 'the requested product')}
Promotion Type: {fields.get('promotion_type', 'promotion')}
Promotion PTR: {fields.get('promotion_ptr', 'N/A')}
Start Date: {fields.get('start_date', 'N/A')}
End Date: {fields.get('end_date', 'N/A')}
Rebate Support: {fields.get('rebate_support', 'N/A')}

Please confirm that these details are accurate so the pricing update workflow can proceed.

Thank you,
Pricing Team
"""
