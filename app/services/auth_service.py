from fastapi import HTTPException, status

from app.core.logger import get_logger
from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import UserRegister


logger = get_logger(__name__)


class AuthService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register(self, data: UserRegister) -> User:

        if self.repository.get_by_email(data.email):
            logger.warning(
                "Registration failed: email already registered | email=%s",
                data.email,
            )

            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

        if self.repository.get_by_phone(data.phone):
            logger.warning(
                "Registration failed: phone already registered | phone=%s",
                data.phone,
            )

            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Phone number already registered",
            )

        user = User(
            full_name=data.full_name,
            email=data.email,
            phone=data.phone,
            password=hash_password(data.password),
        )

        user = self.repository.create(user)

        logger.info(
            "User registered | user_id=%s | email=%s",
            user.id,
            user.email,
        )

        return user

    def login(self, email: str, password: str) -> dict:

        user = self.repository.get_by_email(email)

        if not user:
            logger.warning(
                "Login failed: user not found | email=%s",
                email,
            )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        if not verify_password(password, user.password):
            logger.warning(
                "Login failed: invalid password | email=%s",
                email,
            )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        access_token = create_access_token(
            data={
                "sub": str(user.id),
                "role": user.role.value,
            }
        )

        logger.info(
            "User logged in | user_id=%s | email=%s",
            user.id,
            user.email,
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }