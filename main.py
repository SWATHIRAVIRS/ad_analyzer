from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

class Userprofile(BaseModel):
    name:str
    age:int
    is_student:bool

@app.get("/")
async def root():
    return {"message":"Server is up and running"}

@app.post("/create_user_profile")
async def create_user_profile(user:Userprofile):
  
  return{
    "status":"success",
    "data":user,
    "message":f"Hello {user.name},you are {user.age}"
}
@app.get("/hello/{name}")
async def hello(name:str):
    return {"message":f"Hello {name}"}
