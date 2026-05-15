from fastapi import APIRouter, Depends  
from ..database import Sessionlocal 
from ..crud import create_expense, get_expenses
from ..models import Expense 
from datetime import datetime  
from sqlalchemy.orm import Session


router = APIRouter()

def get_db():
    db = Sessionlocal() 
    try:
        yield db 
    finally: 
        db.close() 

@router.post("/expenses/", response_models=
             sche) 
def create_expense(db: Session = Depends(get_db)):
    return create_expense


@router.get("/expenses", )
def get_expenses(db: Session = Depends(get_db)):
    return get_expenses 



@router.get("/expenses/month/{year}/{month}")
def get_month_expenses(
    year:int, 
    month:int, 
    db: Session = Depends(get_db)
): 
    expenses = db.query(
        expenses.created_at >= datetime(year, month, 1),
        expenses.created_dat <= datetime(year, month+1,1)
    ).all()
    return expenses 




@router.get("expenses/category/{category}")
def get_by_category(
    category:str, 
    db: Session = Depends(get_db)
): 
    return db.query(Expense).filter(
        Expense.category == category
    ).all() 

@router.get("/totals") 
def get_totals(db: Session = Depends(get_db)): 
    expenses = db.query(Expense).all() 
    total_expense = sum(exp.amount for exp in expenses)
    total_salary = 500000 

    remaining_salary = total_salary - total_expense 

    return{
        "total_expense":total_expense, 
        "total_salary":total_salary,
        "remaining_salary":remaining_salary
    }