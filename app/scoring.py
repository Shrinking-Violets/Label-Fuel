from app.model import Product
from app.model import load_products
def scoring(p=Product) -> dict :
    score = 100
    reasons = []
    

    if product.fiber_g > 5:
        score -= 25
        reasons.append("High fiber: GI risk before running")
    return {"score": score, "reason": reasons}
product = load_products()
print(scoring(product[0]))