from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from uuid import uuid4
from pydantic import BaseModel
from datetime import datetime


app = FastAPI()

notes = {}

app.mount("/static", StaticFiles(directory="static"), name="static")


templates = Jinja2Templates(directory="templates")


class Task(BaseModel):
    title: str
    description: str
    created_at: datetime
    status: bool

@app.post("/tasks")
async def tasks(task: Task):

    task_id = str(uuid4())

    new_note = {
        'title': task.title,
        'description': task.description,
        'created_at': task.created_at,
        'status': task.status
    }

    notes['task_id'] = new_note
    return{'messagge': 'Your note successfully added!', 'id': task_id}


@app.get('/', response_class=HTMLResponse)
async def push(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"notes": notes})
