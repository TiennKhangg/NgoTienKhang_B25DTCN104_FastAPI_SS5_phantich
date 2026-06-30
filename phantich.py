from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()
products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]
class ProductUpdate(BaseModel):
    code: str = Field(...)
    name: str = Field(..., min_length=1)
    price: int = Field(..., gt=0)
    stock: int = Field(..., ge=0)
@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):
    for p in products:
        if p["id"] == product_id:
            for item in products:
                if item["code"] == product.code and item["id"] != product_id:
                    raise HTTPException(
                        status_code=400,
                        detail="Product code already exists"
                    )
            p["code"] = product.code
            p["name"] = product.name
            p["price"] = product.price
            p["stock"] = product.stock
            return p
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )