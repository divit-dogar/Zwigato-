from fastapi import HTTPException, status

from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import UserRegister


class AuthService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register(self, data: UserRegister) -> User:

        if self.repository.get_by_email(data.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

        if self.repository.get_by_phone(data.phone):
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

        return self.repository.create(user)

    def login(self, email: str, password: str) -> dict:

        print("STEP 1")

        user = self.repository.get_by_email(email)

        print("STEP 2")

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        print("STEP 3")

        if not verify_password(password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        print("STEP 4")

        access_token = create_access_token(
            data={
                "sub": str(user.id),
                "role": user.role.value,
            }
        )

        print("STEP 5")

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }