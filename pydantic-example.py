from fastapi import FastAPI
app=FastAPI()


@app.get("/")
def hello():
    return {
        "Message":"Welcome to tha landing pageb man"
    }
@app.get("/contact")
def contact():
    return {
        "name":"Ali  Sajid",
        "PhoneNo":"+923043786433",
        "Email":"alisajid@gmail.com"
                }

@app.get("/services")
def services():
    return {
        "Services":["Web Dec","Machine Learning Solution","Ai Automation",
                    "App Dev"]
    }


# from pydantic import BaseModel,Field
# from typing import List,Optional
# class Address(BaseModel):
#     address:str
#     zip_code:int





# class order(BaseModel):
#     order_id:int
#     quantity:int=Field(gt=0)
#     total:int=Field(gt=0)



# class Customer(BaseModel):
#     name=str=Field(min_length=3)
#     age:int=Field(gt=0)
#     address=Address
#     orders:List[order]
#     notes:Optional[str]=None


# raw={
#     "name":"Ali Sajid",
#     "age":20,
#     "address": {
#         "address":"Sahiwal",
#         "zip_code":120303
#     },
#     "orders":[
#         {
#             "order_id":1,
#             "quantity":5,
#             "total":3021
#         },
#         {
#                     "order_id":1,
#                     "quantity":5,
#                     "total":3021
#                 },
#                   {
#                             "order_id":1,
#                             "quantity":5,
#                             "total":3021
#                         },

#     ],
#     "notes":"Ali Sjaid order"
# }

