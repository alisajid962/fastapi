from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

class Course(BaseModel):
    id:int
    name:str
    duration_weeks:int


courses = [
    Course(
        id=1,
        name="Python",
        duration_weeks=8
    ),
    Course(
        id=2,
        name="FastAPI",
        duration_weeks=6
    ),
    Course(
        id=3,
        name="Machine Learning",
        duration_weeks=12
    )
]




@app.get("/courses")
def get_courses():
    return courses




@app.get("/courses/count")
def count_of_courses():
    return {
        "Count":len(courses)
    }




