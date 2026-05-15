from sqlalchemy import Column, Integer, String, Float
from datetime import datetime 
from .database import Base

class Expense(Base): 
    __tablename__ = "expenses" 

    id = Column(Integer, primary_key=True) 
    name = Column(String) 
    amount = Column(Float)
    category = Column(String) 
    created_at = Column(datetime)