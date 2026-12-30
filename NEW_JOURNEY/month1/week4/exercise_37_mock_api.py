import httpx

## python app will fetch produt details from external APIs

def get_product(product_id):
    response = httpx.get(
        f"https://api.example.com/products/{product_id}", 
        timeout=10)
    response.raise_for_status()
    return response.json()

def get_product_test(product_id):
    response = httpx.get(
        f"https://jsonplaceholder.typicode.com/users/{product_id}", 
        timeout=10)
    response.raise_for_status()
    return response.json()

## check now.
data = get_product_test(1)

print("Jsons data is :", data)



    