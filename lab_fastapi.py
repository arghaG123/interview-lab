import asyncio
import time
from fastapi import FastAPI,HTTPException,Depends
from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
from pydantic import BaseModel,Field

app = FastAPI()
security = HTTPBearer()

@app.get("/bad")
async def bad_route():
    time.sleep(5)
    return {"status": "block everyone"}

@app.get("/good-async")
async def good_async_route():
    await asyncio.sleep(5)
    return {"status":"fast and non-blocking"}

@app.get("/good-sync")
def good_sync_route():
   time.sleep(5)
   return {"Status":"safe in threadpool"}

class ItemCreate(BaseModel):
    title : str = Field(min_length=3)
    price : float = Field(gt=0)

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if credentials.credentials != "secret_token":
        raise HTTPException(status_code=401,detail="Invalid Token")
    return {"user":"admin"}

@app.post("/item")
async def create_item(item:ItemCreate , user: dict = Depends(verify_token)):
    return{
        "message":"created",
        "item":item,
        "created_by":user["user"]
    }




