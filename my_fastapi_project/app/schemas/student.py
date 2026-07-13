from pydantic import BaseModel
from typing import Any
from datetime import datetime

class inforstudent(BaseModel):
    full_name: str
    email: str
    major: str
    gpa: float

def ResponseAPI(
    statuscode: str,
    message:str,
    data: Any,
    error:None,
    path: str = ""
):
    return {
        "statuscode": statuscode,
        "message":message,
        "data": data,
        "error":error,
        "path": path,
        "timestamp": datetime.now().isoformat()
    }

