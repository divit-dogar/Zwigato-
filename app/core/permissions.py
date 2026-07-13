from fastapi import Depends, HTTPException, status

from app.api.dependencies import get_current_user
from app.core.enums import UserRole


def require_roles(*roles: UserRole):
    """
    Dependency to restrict endpoint access by role.
    """

    def checker(current_user=Depends(get_current_user)):
        if current_user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action.",
            )

        return current_user

    return checker