from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import os

app = FastAPI(title="Products API")


PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 999.99, "category": "Electronics"},
    {"id": 2, "name": "Headphones", "price": 49.99, "category": "Electronics"},
    {"id": 3, "name": "Coffee Mug", "price": 12.99, "category": "Kitchen"},
    {"id": 4, "name": "Notebook", "price": 4.99, "category": "Stationery"},
]


class Product(BaseModel):
    name: str
    price: float
    category: str


@app.get("/")
def root():
    return {
        "service": "Products API",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat(),
        "env": os.environ.get("APP_ENV", "production"),
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products(category: str = None):
    if category:
        return [p for p in PRODUCTS if p["category"].lower() == category.lower()]
    return PRODUCTS


@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post("/products")
def create_product(product: Product):
    new_id = max(p["id"] for p in PRODUCTS) + 1
    new_product = {"id": new_id, **product.model_dump()}
    PRODUCTS.append(new_product)
    return new_product
