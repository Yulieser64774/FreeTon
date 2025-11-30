from fastapi import FastAPI, Header, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from bot.config import ADMIN_API_KEY
from bot.services.db import SessionLocal, Task, init_db
from decimal import Decimal

app = FastAPI(title='Bot Internal API')
init_db()

def check_api_key(x_api_key: Optional[str] = Header(None)):
    if x_api_key != ADMIN_API_KEY:
        raise HTTPException(status_code=401, detail='Invalid API key')

class TaskIn(BaseModel):
    title: str
    description: Optional[str] = None
    reward: Decimal = 0
    required_action: Optional[str] = None
    payload: Optional[dict] = None
    active: Optional[bool] = True

class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    reward: Decimal
    required_action: Optional[str]
    payload: Optional[dict]
    active: bool

@app.post('/tasks', response_model=TaskOut, dependencies=[Depends(check_api_key)])
def create_task(payload: TaskIn):
    session = SessionLocal()
    task = Task(
        title=payload.title,
        description=payload.description,
        reward=payload.reward,
        required_action=payload.required_action,
        payload=payload.payload,
        active=payload.active
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    session.close()
    return TaskOut(
        id=task.id,
        title=task.title,
        description=task.description,
        reward=task.reward,
        required_action=task.required_action,
        payload=task.payload,
        active=task.active
    )

@app.get('/tasks', response_model=List[TaskOut], dependencies=[Depends(check_api_key)])
def list_tasks():
    session = SessionLocal()
    tasks = session.query(Task).all()
    out = []
    for t in tasks:
        out.append(TaskOut(
            id=t.id,
            title=t.title,
            description=t.description,
            reward=t.reward,
            required_action=t.required_action,
            payload=t.payload,
            active=t.active
        ))
    session.close()
    return out

@app.get('/metrics', dependencies=[Depends(check_api_key)])
def metrics():
    session = SessionLocal()
    users = session.execute('SELECT COUNT(*) FROM users').scalar()
    tasks = session.execute('SELECT COUNT(*) FROM tasks').scalar()
    session.close()
    return {'users': users, 'tasks': tasks}
