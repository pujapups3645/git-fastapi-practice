from fastapi import FastAPI

app = FastAPI()

@app.get("/books")
def books():
    return {"books": ["Python", "FastAPI"]}