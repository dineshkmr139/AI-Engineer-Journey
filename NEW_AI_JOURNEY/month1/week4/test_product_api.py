from unittest.mock import Mock, patch
from product_api import get_product

@patch("product_api.httpx.get")
def test_get_product(mock_get):
    fake_response = Mock()

    fake_response.json.return_value = {
        "product_id": 101,
        "name": "Broadband",
        "status": "ACTIVE"
    }

    mock_get.return_value = fake_response

    result = get_product(101)

    print(result)
    assert result["product_id"] == 101
    assert result["status"] == "ACTIVE"
