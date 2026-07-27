from pydantic import BaseModel,Field,field_validator
class Person(BaseModel):

    email:str=Field(min_length=6)
    password:str=Field(min_length=8)
    is_active: bool =Field(default=True)
    @field_validator("email")
    @classmethod
    def name_validation(cls,value):
        if "@" not in value or "." not in value:
            raise ValueError("Email Must be in Valid Format")
        return value
    @field_validator("password")
    @classmethod
    def pass_validator(cls,value):
        if not any(chr.isupper() for chr in value):
            raise ValueError("Password must contain at least one uppercase letter")

        if not any(chr.islower() for chr in value):
            raise ValueError("Password must contain at least one lowercase letter")

        if not any(char.isdigit() for char in value):
            raise ValueError("Password must contain at least one digit")

        return value
ali=Person(   email="Zain@gmail.com",
    password="ali123Ali")