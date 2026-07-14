from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()

class User(BaseModel):
    user_id: int = Field(gt=0)
    name: str = Field(min_length=3, max_length=20)

    
user1 = User(user_id=1, name="pizza")
user2 = User(user_id=2, name="burger")
users = {
    1: user1,
    2: user2
}

@app.get("/user/{user_id}")
def getuser(user_id: int ):
    if user_id not in users:
        raise HTTPException(status_code=400, detail="User ID doesn't exists")    
    return users.get(user_id)

@app.get("/user/")
def getAllUser(name: str | None = None, limit: int = 10):
    matches = list(users.values())
    if name is not None:
        matches = [ 
                user for user in matches 
                if user.name.lower() == name.lower()
            ]
                
        return matches[:limit]

@app.post("/user/")
def adduser(new_user: User):
    if new_user.user_id in users:
        raise HTTPException(status_code=400, detail="User ID already exists")
    
    users[new_user.user_id] =  new_user
    return new_user

@app.put("/user/{user_id}")
def updateuser(user_id: int, updated_user: User):
    if user_id != updated_user.user_id:
        raise HTTPException(
            status_code=400,
            detail="Path user_id and body user_id must match"
        )

    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")


    users[user_id] = updated_user

    return users.get(user_id)

@app.delete("/user/{user_id}")
def deluser(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found to delete")
       
    users.pop(user_id)
    return users