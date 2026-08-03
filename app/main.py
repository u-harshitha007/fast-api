from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI E-commerce application!"}

@app.get("/items/{item_id}")
def get_product(id: int):
    products = ["Brush", "Shampoo", "Soap", "Toothpaste"]
    if 0 <= id < len(products):
        return {"item_id": id, "product": products[id]}
    else:
        raise HTTPException(status_code=404, detail="Item not found")
