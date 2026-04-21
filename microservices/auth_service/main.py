from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

class Login(BaseModel):
    username:str
    password:str
@app.post("/login")
def login(user:Login):
    if user.username=="admin" and user.password=="password":
        return {"message":"Login succesfully"}
    return {"message":"Invalid Creadentials"}
 