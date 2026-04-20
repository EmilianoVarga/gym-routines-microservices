from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title='Routines Service', version='1.0.0')

class RoutineCreate(BaseModel):
    user_id: int
    title: str
    goal: str
    days_per_week: int

class Routine(RoutineCreate):
    id: int

routines: List[Routine] = [
    Routine(id=1, user_id=2, title='Push Pull Legs', goal='Hipertrofia', days_per_week=5),
    Routine(id=2, user_id=2, title='Full Body', goal='Principiante', days_per_week=3)
]

@app.get('/health')
def health():
    return {'status': 'ok', 'service': 'routines-service'}

@app.get('/routines', response_model=List[Routine])
def get_routines():
    return routines

@app.get('/routines/{routine_id}', response_model=Routine)
def get_routine(routine_id: int):
    for routine in routines:
        if routine.id == routine_id:
            return routine
    raise HTTPException(status_code=404, detail='Rutina no encontrada')

@app.get('/users/{user_id}/routines', response_model=List[Routine])
def get_user_routines(user_id: int):
    return [r for r in routines if r.user_id == user_id]

@app.post('/routines', response_model=Routine, status_code=201)
def create_routine(payload: RoutineCreate):
    new_id = max([r.id for r in routines], default=0) + 1
    routine = Routine(id=new_id, **payload.model_dump())
    routines.append(routine)
    return routine
