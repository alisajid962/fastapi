from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name: Annotated[str,Field(max_length=30,title="Name of the student",description="Give me the name of the fields",examples=["ali","zain"])]
    age:int
    email:EmailStr
    linkdin_url:AnyUrl
    weight:Annotated[float,Field(gt=0,strict=True)]
    married:Annotated[bool,Field(default=None,description="IS patient married or not ")]
    allergies: Annotated[Optional[List[str]],Field(default=None,max_length=5)]
    contact_details:Dict[str,str]







def inset_patient_data(patient:Patient):
    print(   patient.name)
    print(patient.age)
    print(patient.allergies)




def update_patient_data(patient:Patient):
    print(   patient.name)
    print(patient.age)
    print("Patient updated")



patient_info={
    "name":"zain",
     "age":30,
    "email":"abc@gmail.com",
    "linkdin_url":"http://linkdin.com/1230",
     "weight":  56.3,
     "married":True,
     
     "contact_details":{
        
         "phone":"30890480840"
     }
}
patient1=Patient(**patient_info)
inset_patient_data(patient1)
update_patient_data(patient1)
