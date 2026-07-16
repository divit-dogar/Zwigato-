from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import traceback

from fastapi.security import OAuth2PasswordRequestForm

from app.api.dependencies import get_current_user
from app.models.user import User

from app.core.enums import UserRole
from app.core.permissions import require_roles


from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    Token,
    UserLogin,
    UserRegister,
    UserResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201,
)
def register(
    user: UserRegister,
    db: Session = Depends(get_db),
):
    repository = UserRepository(db)
    service = AuthService(repository)

    return service.register(user)

@router.post(
    "/login",
    response_model=Token,
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    repository = UserRepository(db)
    service = AuthService(repository)

    return service.login(
        email=form_data.username,
        password=form_data.password,
    )
@router.get(
    "/me",
    response_model=UserResponse,
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    try:
        repository = UserRepository(db)
        service = AuthService(repository)

        return service.login(
            email=form_data.username,
            password=form_data.password,
        )

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )