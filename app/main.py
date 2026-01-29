from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from app.database.session import AsyncSession,get_db
from typing import Annotated
from uuid import uuid4

app = FastAPI()

class Template(BaseModel):
    name: str
    email: str
    message: str
    
SessionDep = Annotated[AsyncSession, Depends(get_db)]
    

@app.post("/form")
async def get_data(data: Template, session: SessionDep):
    """Just for get data : name, email, message"""
    try:
        name = data.name
        email = data.email
        message = data.message
        id = uuid4()
        
        await session.add(data)
        await session.commit()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
    