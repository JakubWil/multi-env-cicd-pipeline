import os

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "API works"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {
        "version": os.getenv("APP_VERSION", "dev"),
        "environment": os.getenv("APP_ENV", "local"),
    }
