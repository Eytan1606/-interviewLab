from fastapi import Depends, APIRouter
from app.schemas.user import UserOut
from app.utils.deps import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("/me", response_model=UserOut)
def read_users_me(user: User = Depends(get_current_active_user)):
    return user
