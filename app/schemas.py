from pydantic import BaseModel

# Schema for creating a new user
class UserCreate(BaseModel):
    username: str
    password: str

# Schema for reading user data (without password)
class User(BaseModel):
    id: int
    username: str

    # Pydantic's orm_mode will tell the Pydantic model to read the data
    # even if it is not a dict, but an ORM model (or any other arbitrary object with attributes).
    class Config:
        orm_mode = True