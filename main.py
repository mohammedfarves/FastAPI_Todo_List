from fastapi import FastAPI , Depends
from schemas import Todo as TodoSchema , TodoCreate
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import Todo as TodoModel
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for now (frontend access)
    allow_credentials=True,
    allow_methods=["*"],  # Allow GET, POST, PUT, DELETE, OPTIONS, etc.
    allow_headers=["*"],  # Allow all headers (Content-Type, Authorization, etc.)
)


app.mount("/static", StaticFiles(directory="static"), name="static")


Base.metadata.create_all(bind = engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
# dependency for getting db session

#post route  create todo  crete panna post method use pannuvom
@app.post("/todos", response_model= TodoSchema) #specify response model
def create(todo: TodoCreate, db: Session = Depends(get_db)): #dependency injection
    db_todo = TodoModel(**todo.dict()) #create model instance
    db.add(db_todo) #add to session
    db.commit() #save to db
    db.refresh(db_todo) #get updated instance from db
    return db_todo #return the created todo

#get route to fetch all todos
@app.get("/todos", response_model= list[TodoSchema])
def read_todos(db: Session = Depends(get_db)):
    return db.query(TodoModel).all() #query all todos

#get single todo by id
@app.get("/todos/{todo_id}", response_model= TodoSchema)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

#put route to update todo
@app.put("/todos/{todo_id}", response_model= TodoSchema)
def update_todo(todo_id: int, updated: TodoCreate, db: Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in updated.dict().items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo

#delete route to delete todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"detail": "Todo deleted"}
