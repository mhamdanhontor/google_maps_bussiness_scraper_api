# main.py

from fastapi import FastAPI
from api.routes import router
from config import APP_NAME

app = FastAPI(title=APP_NAME)

app.include_router(router)


@app.get("/")
def health_check():
    return {"status": "API is running"}
