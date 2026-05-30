
from fastapi import FastAPI

app = FastAPI(title="FastBite API")

@app.get("/")
def root():
    return {"message":"FastBite API Running"}
