from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List

app = FastAPI(title='Auth Service', version='1.0.0')

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    role: str = 'client'

class User(UserCreate):
    id: int

users: List[User] = [
    User(id=1, name='Carlos', email='carlos@example.com', role='admin'),
    User(id=2, name='Ana', email='ana@example.com', role='client')
]

@app.get('/health')
def health():
    return {'status': 'ok', 'service': 'auth-service'}

@app.get('/users', response_model=List[User])
def get_users():
    return users

@app.get('/users/{user_id}', response_model=User)
def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail='Usuario no encontrado')

@app.post('/users', response_model=User, status_code=201)
def create_user(payload: UserCreate):
    new_id = max([u.id for u in users], default=0) + 1
    user = User(id=new_id, **payload.model_dump())
    users.append(user)
    return user
