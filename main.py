from fastapi import FastAPI
from database import engine
from models import Base
from routers import events

app = FastAPI()

app.include_router(events.router)

@app.get("/")
def read_root():
    return {"message": "Server is running"}

Base.metadata.create_all(bind=engine)