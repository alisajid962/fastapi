from fastapi import FastAPI ,Path,HTTPException,Query
from fastapi.responses import JSONResponse
import json
from pydantic import BaseModel,computed_field,Field
from typing import Annotated,Literal


class Patient(BaseModel):
    id:Annotated[str,Field(...,description="id of the patient",examples=["P001"])]
    name:Annotated[str,Field(...,description="Name of the patient",)]
    city:str=Field(...,description="city of the patient")
    age:Annotated[int,Field(...,gt=0,lt=120,description="Age must be gretaer than 0" )]
    gender:Annotated[Literal['male', 'female','others'],Field(...,description="gender of patient")]
    height:Annotated[float,Field(...,gt=0,description="Height of the patient in meters")]
    weight:float=Field(...,gt=0,description="Weight of the patient in kgs")
    @computed_field
    @property
    def bmi(self)     ->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    @computed_field
    @property
    def verdict(self) ->str:
        if self.bmi<18.5:
            return "Underweight"
        elif self.bmi<30:
            return "normal"
        else:
            return "Obese "


    


app = FastAPI()
@app.get("/")
def hello():
    return {
        "message":"Patient management system API"
    }



@app.get("/about")
def about():
    return {"m":"A fully functional api to manage your patient records"}


def load_data():
    with open("patients.json","r") as f:
        data=json.load(f)
    return data


def save_data(data):
    with open("patients.json","w")as file:
        json.dump(data,file)




@app.get("/view")
def view():
    data=load_data()
    return data


@app.get("/patient/{patient_id}")
def view_patient(patient_id: str=Path(...,description="Id of the patient in the database",examples="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail="Pateint is not in database.!")


@app.get("/sort")
def sort_patients(sort_by:str =Query(...,description="Sort on the basis of height,weight,or bmi"),order:str=Query("asc",description="sort in asc and descending order.")):
    valid_fields=["height","weight","bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"inavlidn nfield select from {valid_fields}")
    if order not in ["asc","dsce"]:
        raise HTTPException(status_code=400,detail=f"Inavlid order select from asc and dsce")
    sort_order= True if order=="desc" else False
    data =load_data()
    sorted_data=sorted(data.values(),key= lambda x:x.get(sort_by,0),reverse=sort_order)
    return sorted_data

@app.post("/create")
def create_patient(patient:Patient):
    #load existiing data
    data=load_data() #in dictionary form

    #check if the patient already exists 
    if patient.id in data:
        raise HTTPException(status_code=400,description="Patient Already Exist")

    #new patient add but first convert the pydantic obejct to post it in the dictionary

    data[patient.id] =patient.model_dump(exclude=['id'])

    #now save it iin the json file
    save_data(data)

    #showing the resonse
    return JSONResponse(status_code=201,content={
        "message":"Patient created"
    })












