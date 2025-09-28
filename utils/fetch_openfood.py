import requests

def fetch_product(barcode: str):
    url = f"https://world.openfoodfacts.org/api/v2/product/{barcode}.json"
    response = requests.get(url)
    if response.status_code != 200:
        return {"error": "Product not found"}

    data = response.json()
    product = data.get("product", {})
    return {
        "code": product.get("code"),
        "name": product.get("product_name_en") or product.get("product_name"),
        "brand": product.get("brands"),
        "ingredients": product.get("ingredients_text_en") or product.get("ingredients_text"),
        "allergens": product.get("allergens"),
        "nutri_score": product.get("nutriscore_grade"),
        "nova_group": product.get("nova_group"),
        "nutrients": {
            "energy_kcal": product.get("nutriments", {}).get("energy-kcal_100g"),
            "fat": product.get("nutriments", {}).get("fat_100g"),
            "sugars": product.get("nutriments", {}).get("sugars_100g"),
            "proteins": product.get("nutriments", {}).get("proteins_100g"),
            "salt": product.get("nutriments", {}).get("salt_100g"),
            "fiber": product.get("nutriments", {}).get("fiber_100g"),
        },
        "image": product.get("image_front_url"),
    }
