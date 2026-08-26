
A simple backend project I'm building while learning **FastAPI** and backend development from scratch..

This project is mainly for understanding how APIs work, how requests and responses are handled, and how data can be validated using Pydantic and also with databases further

## What I've learned so far

- Basic FastAPI setup
- API routes
- GET requests
- POST requests
- Path parameters
- Request bodies
- Pydantic models
- Data validation
- HTTP exceptions
- Creating posts
- Temporary in-memory data storage
- Auto-generated IDs
- Testing APIs with Postman
- Automatic API documentation with Swagger UI

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Postman

## API Routes

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/items/{item_id}` | Get a product by ID |
| POST | `/items/` | Create a product |
| POST | `/create-posts` | Create a post |
| GET | `/posts/{post_id}` | Get a post by ID |

## Example: Create a Post

**POST**

```text
/create-posts

{
    "title": "My first post",
    "content": "FastAPI"
}

{
    "message": "Post created successfully",
    "data": {
        "title": "My first post",
        "content": "Learning FastAPI",
        "id": 1234
    }
}
