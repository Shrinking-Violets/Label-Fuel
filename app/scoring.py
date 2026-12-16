from app.model import Product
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

    if p.sodium_mg < 100:
        score -= 15
        reasons.append("Sweat losses deplete sodium, so very low sodium per serving is less helpful for fluid retention and electrolyte balance during prolonged or warm sessions.")
    
    if p.fat_g > 5:
        score -= 20
        reasons.append("Fat digests slowly and can sit heavy or trigger stomach upset during active exercise.") 
    return {"score": score, "reasons": reasons}

# Protien to carbs ratio
def score_recovery(p:Product):
    score = 100
    reasons = []
    if p.protien_g> 0:
        ratio = p.carbs_g/p.protien_g
        if  ratio < 1:
            score -= 20
            reasons.append(f"Carb-to-protein ratio is too low ({ratio:.1f}:1, target 1:1 to 4.5:1); low carbs relative to protein slows glycogen recovery.")
        elif ratio > 4.5:
            score -=20
            reasons.append(f"Carb-to-protein ratio is too high ({ratio:.1f}:1, target 1:1 to 4.5:1); heavy on carbs with relatively little protein.")
        
    else:
        score -= 20
        reasons.append("No protein per serving (0g), so a valid carb-to-protein recovery ratio cannot be achieved.")

if __name__ == "__main__":
    products = load_products()
    for i, product in enumerate(products, start=1):
        score_pre_run(), score_recovery() 
