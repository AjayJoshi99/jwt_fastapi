from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from app.core.dependencies import get_db
from app.schemas.user import RegisterRequest
from app.services.auth_service import AuthService

admin_router = APIRouter()

@admin_router.post("/register")
def register_admin(user_data : RegisterRequest, db : Session = Depends(get_db) ):
    return AuthService(db).register_admin(user_data)