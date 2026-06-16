from pydantic import BaseModel
from pydantic import EmailStr

class UserCreate(BaseModel):

    full_name: str

    email: EmailStr

    password: str