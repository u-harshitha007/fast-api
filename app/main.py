from fastapi import FastAPI, Body, HTTPException
from pydantic import BaseModel
from random import randrange
app = FastAPI()


# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI E-commerce application!"}


# Get item by ID
@app.get("/items/{item_id}")
def get_product(item_id: int):
    products = ["Brush", "Shampoo", "Soap", "Toothpaste"]

    if 0 <= item_id < len(products):
        return {
            "item_id": item_id,
            "product": products[item_id]
        }
    else:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )


# Create product
@app.post("/items/")
def create_product(item: dict = Body(...)):
    return {
        "message": "Product created successfully",
        "item": item
    }


# Pydantic Model
class Post(BaseModel):
    title: str
    content: str


# Create post
@app.post("/create-posts")
def create_post(post: Post):
post_dict = post.dict()
post_dict["id"] = randrange(0,10000)
my_posts.append()
    return {
        "message": "Post created successfully",
        "data": post
    }


# Get post by ID
@app.get("/posts/{id}")
def get_post(id: int):
    return {
        "post_detail": f"Here is post id: {id}"
    }