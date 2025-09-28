from fastapi import APIRouter
from utils.fetch_openfood import fetch_product
from services.scoring import compute_health_score

router = APIRouter()

@router.get("/scan/{barcode}")
def scan_product(barcode: str):
    product = fetch_product(barcode)
    if "error" in product:
        return product
    
    # add health score
    score = compute_health_score(product)
    product["health_score"] = score # type: ignore
    return product
