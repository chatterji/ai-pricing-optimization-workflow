from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
MOCK_DATA_DIR = PROJECT_ROOT / "mock_data"
RESULTS_DIR = PROJECT_ROOT / "results"
REQUIRED_FIELDS = ["supplier", "market", "product", "product_id", "promotion_type", "frontline_ptr", "promotion_ptr", "quantity_demand", "start_date", "end_date", "rebate_support"]
