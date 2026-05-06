from src.validate_pricing_fields import validate_pricing_request

def test_valid_request_passes():
    fields = {"supplier":"Sample Supplier","market":"Sample Market","product":"Sample Product","product_id":"123","promotion_type":"BOGO","frontline_ptr":32.10,"promotion_ptr":17.40,"quantity_demand":1,"start_date":"2024-04-01","end_date":"2024-04-30","rebate_support":14.70}
    result = validate_pricing_request(fields)
    assert result["is_valid"] is True
    assert result["missing_fields"] == []

def test_missing_required_field_fails():
    result = validate_pricing_request({"supplier":"Sample Supplier","market":"Sample Market"})
    assert result["is_valid"] is False
    assert "product" in result["missing_fields"]
