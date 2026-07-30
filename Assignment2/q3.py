from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class Task(BaseModel):
    id:int|None=None
    title:str|None
    done:bool=False


tasks = [
    Task(id=1, title="Learn Python", done=True),
    Task(id=2, title="Learn FastAPI", done=False),
    Task(id=3, title="Learn Pydantic", done=True),
    Task(id=4, title="Build FastAPI project", done=False),
    Task(id=5, title="Practice APIs", done=False)
]
total=len(tasks)
pending_count=0
completed=0

@app.get("/tasks")
def view_task():
    return tasks

@app.get("/tasks/pending")
def pending_tasks():
    pending_list=[]
    for task in tasks:
        if task.done==False:
            pending_list.append(task)
            global pending_count
            pending_count+=1
        else:
            continue
    return pending_list
@app.get("/tasks/completed")
def completed_tasks():
    Completed_list=[]
    for task in tasks:
            if task.done==True:
               Completed_list.append(task)

               global completed
               completed+=1
            else:
                continue
    return Completed_list

@app.get("/tasks/stats")
def stats():
    return {
        "total":total,
        "done":completed,
        "pending": pending_count
    }





