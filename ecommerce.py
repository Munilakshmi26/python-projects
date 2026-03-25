from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Storage
products = []
cart = []

# Models
class Product(BaseModel):
    name: str
    price: float

# Home
@app.get("/")
def home():
    return {"message": "E-Commerce API Running"}

# Add product
@app.post("/add_product")
def add_product(product: Product):
    products.append(product)
    return {"message": "Product added"}

# View products
@app.get("/products")
def get_products():
    return products

# Add to cart
@app.post("/add_to_cart/{index}")
def add_to_cart(index: int):
    if index < len(products):
        cart.append(products[index])
        return {"message": "Added to cart"}
    return {"error": "Invalid product index"}

# View cart
@app.get("/cart")
def view_cart():
    return cart

# Place order
@app.post("/order")
def place_order():
    total = sum(item.price for item in cart)
    cart.clear()
    return {"message": "Order placed", "total": total}