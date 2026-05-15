from sqlalchemy.orm import Session 
from .schemas import ExpenseCreate 
from .models import Expense


def create_expense(db:Session, expense: ExpenseCreate): 
    db_expense = ExpenseCreate()
    db.add(db_expense) 
    db.commit()
    db.refresh(db_expense) 

    return db_expense 

def get_expenses(db: Session):
    return db.query(Expense).all()