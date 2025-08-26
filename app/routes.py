from fastapi import APIRouter
from app.services import predict
from app.schemas import InputData, OutputData

router = APIRouter()

@router.post('/', response_model=OutputData)
def index(data: InputData):
    pred = predict(data.text)
    try:
        if pred is not None:
            res = {
                "status": True,
                "is_spam": True if pred == 1 else False
            }
            return res
        else:
            res = {
                "status": False,
                "is_spam": None
            }
            return res
    except Exception:
        res = {
            "status": False,
            "is_spam": None
        }
        return res
