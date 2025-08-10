from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()



user_db={
    1:{"name":"galla","age":30},
    2:{"name": "kumar","age":32},
    3:{"name":"sudhanshu","age":31}
}



class User(BaseModel):
    name:str
    age:int


@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id]=user.dict()
        return {"message":"user updated successfully","user":user_db[user_id]}
    else:
        return {"message" :"user not found"}