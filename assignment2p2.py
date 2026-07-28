from fastapi import FastAPI
app=FastAPI()

class Course:
    id:int
    name:str
    duration_weeks:int


Courses_Objects=[ {"id": 1, "name": "Database", "duration_weeks": 2},
    {"id": 2, "name": "OOP", "duration_weeks": 2},
  {"id": 3, "name": "FastAPI", "duration_weeks": 3}
]

@app.get("/courses")
def get_courses():
    return