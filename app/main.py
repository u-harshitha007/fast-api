from fastapi import FastAPI, Body, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI E-commerce application!"}


@app.get("/items/{item_id}")
def get_product(item_id: int):
    products = ["Brush", "Shampoo", "Soap", "Toothpaste"]

    if 0 <= item_id < len(products):
        return {"item_id": item_id, "product": products[item_id]}
    else:
        raise HTTPException(status_code=404, detail="Item not found")


@app.post("/items/")
def create_product(item: dict = Body(...)):
    return {
        "message": "Product created successfully",
        "item": item
    }


class Post(BaseModel):
    title: str
    content: str


@app.post("/create-posts")
def create_post(post: Post):
    return {
        "title": post.title,
        "content": post.content
    }

    @app.get("/posts")
    def get_posts():
        return {"data" : create_posts}


@app.get("/posts/{post_id}")
def get_post(id):
print(id)
return{"post deatil: f"here is post id: {id}"}