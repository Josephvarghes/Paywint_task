from fastapi import FastAPI  
from .database import Base, engine  
from .routes import expense 

Base.metadata.create_all(bind=engine)


app = FastAPI() 

app.include_router(expense.router)
