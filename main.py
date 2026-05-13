from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def run_first_api():
    return {"message": "Heeyooo! We built our very first API!"}

