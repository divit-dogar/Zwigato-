from uuid import UUID

from fastapi import HTTPException, status

from app.models.notification import Notification
from app.models.user import User
from app.repositories.notification_repository import NotificationRepository


class NotificationService:
    def __init__(
        self,
        notification_repository: NotificationRepository,
    ):
        self.notification_repository = notification_repository

    def create_notification(
        self,
        user_id: UUID,
        title: str,
        message: str,
    ) -> Notification:

        notification = Notification(
            user_id=user_id,
            title=title,
            message=message,
        )

        return self.notification_repository.create(notification)

    def get_my_notifications(
        self,
        current_user: User,
    ):
        return self.notification_repository.get_user_notifications(
            current_user.id
        )

    def mark_as_read(
        self,
        notification_id: UUID,
        current_user: User,
    ):

        notification = self.notification_repository.get_by_id(
            notification_id
        )

        if notification is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Notification not found",
            )

        if notification.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not allowed to access this notification",
            )

        notification.is_read = True

        self.notification_repository.save(notification)

        return notification

    def delete_notification(
        self,
        notification_id: UUID,
        current_user: User,
    ):

        notification = self.notification_repository.get_by_id(
            notification_id
        )

        if notification is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Notification not found",
            )

        if notification.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not allowed to delete this notification",
            )

        self.notification_repository.delete(notification)