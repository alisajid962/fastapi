from fastapi import FastAPI ,Path,HTTPException,Query
from fastapi.responses import JSONResponse
import json
from pydantic import BaseModel,computed_field,Field
from typing import Annotated,Literal,Optional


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

class PateintUpdate(BaseModel):
    name: Optional[str] = None
    city: Optional[str] = None
    age: Optional[int] = Field(
        default=None,
        gt=0,
        lt=120
    )
    weight: Optional[float] = None
    height: Optional[float] = Field(
        default=None,
        gt=0
    )
    weight: Optional[float] = Field(
        default=None,
        gt=0
    )
    gender: Optional[Literal["male", "female", "others"]] = None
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
  





@app.get("/patients/{patient_id}")
def get_patient(patient_id:str):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=400,description="Patient not exist....")
    return  data[patient_id]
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

@app.patch("/patients/update/{patient_id}")
def update_patient(patient_id,patient:PateintUpdate):
    data=load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="Pateint not found error")
    patient_data=patient.model_dump(exclude_unset=True) 
    data[patient_id].update(patient_data)
    updated_patient=Patient(
        id=patient_id,
        **data[patient_id]
    )
    data[patient_id] = updated_patient.model_dump(
        exclude={
            "id"
        }
    )  
    save_data(data)
    return {
        "message": "Patient updated successfully",
        "patient": updated_patient
    }


        

@app.post("/create")
def create_patient(patient:Patient):
    #load existiing data
    data=load_data() #in dictionary form
    id =patient.id
    #check if the patient already exists 
    if id in data:
        raise HTTPException(status_code=400,detail="Patient Already present")
    data[id]=patient.model_dump(exclude={
        "id"
    })

    save_data(data)
    return {
        "message": "Patient created successfully",
        "patient": patient
    }
  
    #new patient add but first convert the pydantic obejct to post it in the dictionary
    # data[patient.id] =patient.model_dump(exclude=['id'])
    #now save it iin the json file
    

    # ======================================
@app.delete("/patients/{patient_id}")
def delete_patient(patient_id:str):
    data = load_data()
    if  patient_id not in data:
        raise HTTPException(status_code=404,detail="Patient not found Error")
    
    deleted_patient=data.pop(patient_id)
    
    save_data(data)

    return {
        "message": "Patient deleted successfully",
        "patient": deleted_patient
    }










