from pydantic import BaseModel
from typing import List

class CvResponse(BaseModel):
    id: int
    filename: str
    full_name: str
    email: str
    phone: str
    location: str
    skills: List[str]

class CvListItem(BaseModel):
    id: int
    filename: str
    full_name: str
    email: str
