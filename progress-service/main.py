from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title='Progress Service', version='1.0.0')

class ProgressCreate(BaseModel):
    user_id: int
    routine_id: int
    week: int
    weight_kg: float
    completed_sessions: int

class Progress(ProgressCreate):
    id: int

progress_entries: List[Progress] = [
    Progress(id=1, user_id=2, routine_id=1, week=1, weight_kg=72.0, completed_sessions=4),
    Progress(id=2, user_id=2, routine_id=1, week=2, weight_kg=71.5, completed_sessions=5)
]

@app.get('/health')
def health():
    return {'status': 'ok', 'service': 'progress-service'}

@app.get('/progress', response_model=List[Progress])
def get_progress():
    return progress_entries

@app.get('/users/{user_id}/progress', response_model=List[Progress])
def get_user_progress(user_id: int):
    return [p for p in progress_entries if p.user_id == user_id]

@app.post('/progress', response_model=Progress, status_code=201)
def create_progress(payload: ProgressCreate):
    new_id = max([p.id for p in progress_entries], default=0) + 1
    entry = Progress(id=new_id, **payload.model_dump())
    progress_entries.append(entry)
    return entry

@app.get('/progress/{progress_id}', response_model=Progress)
def get_progress_by_id(progress_id: int):
    for entry in progress_entries:
        if entry.id == progress_id:
            return entry
    raise HTTPException(status_code=404, detail='Progreso no encontrado')
