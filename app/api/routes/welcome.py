from fastapi import APIRouter

router = APIRouter()

@router.get("/welcome")
def welcome():
    return{
        "MESSAGE" : "Welcome to the WELCOME ROUTER!! "
    }


