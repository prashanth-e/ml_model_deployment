
from pydantic import BaseModel

class Token(BaseModel):
    access_token : str
    token_type : str


# Define input schema
class DiseaseInput(BaseModel):
    fever: int
    cough: int
    fatigue: int
    headache: int
    age: int