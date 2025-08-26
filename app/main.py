from fastapi import FastAPI
from app.routes import router

app = FastAPI(title='Spam Classifier')
app.include_router(router)