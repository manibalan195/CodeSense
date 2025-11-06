from pydantic import BaseModel

# 🧾 Schema for user signup/login
class User(BaseModel):
    username: str
    password: str
