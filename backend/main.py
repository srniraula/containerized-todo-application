from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from urllib.parse import quote_plus
import os
import time

app = FastAPI()

# ── CORS ──
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ────────────────────────────
# DATABASE SETUP
# ────────────────────────────

DB_HOST = os.getenv("DB_HOST", "db")
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = quote_plus(os.getenv("DB_PASSWORD", "root@123"))
DB_NAME = os.getenv("DB_NAME", "tododb")

DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"

# Engine — the actual connection to MySQL
engine = create_engine(DATABASE_URL)

# SessionLocal — each request gets its own session
SessionLocal = sessionmaker(bind=engine)

# Base — all models inherit from this
Base = declarative_base()

# ────────────────────────────
# MODEL (maps to DB table)
# ────────────────────────────

class Todo(Base):
    __tablename__ = "todos"

    id    = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    done  = Column(Boolean, default=False)

# ────────────────────────────
# STARTUP — create table
# ────────────────────────────

@app.on_event("startup")
def startup():
    for i in range(15):
        try:
            Base.metadata.create_all(bind=engine)  # creates table if not exists
            print("DB connected and table ready")
            return
        except Exception as e:
            print(f"DB not ready yet, retrying... ({i+1}/10)")
            time.sleep(3)
    raise Exception("Could not connect to database")

# ────────────────────────────
# DEPENDENCY — DB session per request
# ────────────────────────────

def get_db():
    db = SessionLocal()
    try:
        yield db        # give session to the route
    finally:
        db.close()      # always close after request

# ────────────────────────────
# PYDANTIC SCHEMAS
# ────────────────────────────

class TodoCreate(BaseModel):
    title: str

class TodoUpdate(BaseModel):
    done: bool

# ────────────────────────────
# ROUTES
# ────────────────────────────

# GET all todos
@app.get("/todos")
def get_todos(db: Session = Depends(get_db)):
    return db.query(Todo).order_by(Todo.id.desc()).all()

# POST new todo
@app.post("/todos")
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    new_todo = Todo(title=todo.title)   # create model instance
    db.add(new_todo)                    # stage it
    db.commit()                         # save to DB
    db.refresh(new_todo)                # get generated id back
    return new_todo

# PATCH toggle done
@app.patch("/todos/{todo_id}")
def update_todo(todo_id: int, update: TodoUpdate, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.done = update.done
    db.commit()
    db.refresh(todo)
    return todo

# DELETE todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"message": "Deleted"}