from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI E-commerce application!"}

@app.get("/items/{item_id}")
def get_product(id: int):
    products = ["Brush", "Shampoo", "Soap", "Toothpaste"]
    return products[id] if products[id] else  HTTPException(status_code=404, detail="Item not found")
    
