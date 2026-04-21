from fastapi import FastAPI
from app.db.database import Base, engine
from app.models.user import User

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "API running"}