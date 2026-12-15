from pydantic import BaseModel 

class Product(BaseModel):
    name:str
    serving_g:float
    carbs_g:float
    sugar_g:float
    fiber_g:float
    fat_g:float
    protein_g:float
    sodium_mg:float
    caffine_mg:float = 0.0
    ingredients:list[str] = []

import json
from pathlib import Path

def load_products(path="data/products.json"):
    rows = json.loads(Path(path).read_text())
    return [Product(**row) for row in rows]
