from fastapi import FastAPI

app=FastAPI(
    title="Assignment2 of api",
    version="1.0.0.0"
)

@app.get("/")
def hello():
    return {
        "message":"Welcome to my api",

    }
@app.get("/ping")
def ping():
    return {
        "ping":"pong"
    }
@app.get("/about",tags=["info"],summary="A api endpoint to get the info of evey thing ")
def about():
    return {
        "name":"ali sajid",
        "course_name":"agentic Ai",
        "Today_day":"13"
    }
