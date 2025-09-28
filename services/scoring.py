def compute_health_score(product: dict) -> int:
    score = 100
    nutrients = product.get("nutrients", {})

    # Always coerce None → 0
    sugar = nutrients.get("sugars") or 0
    salt = nutrients.get("salt") or 0
    protein = nutrients.get("proteins") or 0
    fiber = nutrients.get("fiber") or 0

    # penalties
    if sugar > 10:
        score -= 20
    if salt > 1:
        score -= 15
    if product.get("nutri_score") in ["d", "e"]:
        score -= 20
    if product.get("nova_group") == 4:
        score -= 15

    # rewards
    if protein > 8:
        score += 15
    if fiber > 3:
        score += 10

    return max(0, min(score, 100))  # clamp 0–100
