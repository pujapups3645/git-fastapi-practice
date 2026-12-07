from fastapi import FastAPI
app = FastAPI()
@app.get("/users")
def users():
    return {"users": ["Alice", "Bob"]}

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}

@app.get("/books")
def books():
    return {"books": ["Python", "FastAPI"]}

@app.get("/users")
def users():
    return {"users": ["Alice", "Bob"]}


@app.get("/items")
def items():
    return {"items": ["Item1", "Item2"]}