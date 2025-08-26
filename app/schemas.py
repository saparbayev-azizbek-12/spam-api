from pydantic import BaseModel

class InputData(BaseModel):
    text: str

class OutputData(BaseModel):
    status: bool
    is_spam: bool|None