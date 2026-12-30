import httpx

def get_product(product_id):
    response = httpx.get(
        f"https://api.example.com/products/{product_id}"
    )
    response.raise_for_status()
    return response.json()

