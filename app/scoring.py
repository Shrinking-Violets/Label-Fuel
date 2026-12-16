from app.model import Product
from app.model import load_products
from app.model import Product, load_products

def score_pre_run(p: Product) -> dict:
    score = 100
    reasons = []

    if p.fiber_g > 5:
        score -= 25
        reasons.append("High fiber: GI risk before running")
    if p.fat_g > 10:
        score -= 25
        reasons.append("High fat: slow digestion")
    if p.carbs_g < 20:
        score -= 20
        reasons.append("Low carbs for fuel")

    return {"score": score, "reasons": reasons}


products = load_products()

for p in products:
    result = score_pre_run(p)
    print(p.name, result["score"], result["reasons"])


