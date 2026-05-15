from pydantic import BaseModel 
from datetime import datetime 

class ExpenseCreate(BaseModel): 
    name:str
    amount:float
    category:str 

class ExopenseResponse(ExpenseCreate): 
    id: int 
    created_at: datetime 

    

