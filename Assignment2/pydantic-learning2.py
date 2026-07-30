from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name: str
    age:int
    email:EmailStr
    linkdin_url:AnyUrl
    weight:float
    married:bool
    allergies: Optional[List[str]]
    contact_details:Dict[str,str]

    @field_validator("email")
    @classmethod
    def email_validator(cls,value):
        valid_domains=["hdfc.com","icici.com"]
        domain_name=value.split("@")[-1]
        if domain_name not in valid_domains:
            raise ValueError("Not a valid Domain")

        return value
    @field_validator("name",mode="after")
    @classmethod
    def name_transform(cls,value):
        return value.upper()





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
    "email":"abc@hdfc.com",
    "linkdin_url":"http://linkdin.com/1230",
     "weight":  56.3,
     "married":True,
     "allergies":["scabies","Nausea"],
     "contact_details":{
        
         "phone":"30890480840"
     }
}
patient1=Patient(**patient_info)
inset_patient_data(patient1)
update_patient_data(patient1)
