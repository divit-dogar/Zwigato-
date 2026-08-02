from uuid import UUID

from fastapi import HTTPException, status

from app.core.logger import get_logger
from app.models.notification import Notification
from app.models.user import User
from app.repositories.notification_repository import NotificationRepository


logger = get_logger(__name__)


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

        notification = self.notification_repository.create(
            notification
        )

        logger.info(
            "Notification created "
            "| notification_id=%s | user_id=%s | title=%s",
            notification.id,
            user_id,
            title,
        )

        return notification

    def get_my_notifications(
        self,
        current_user: User,
    ):
        notifications = (
            self.notification_repository.get_user_notifications(
                current_user.id
            )
        )

        logger.info(
            "Notifications fetched | user_id=%s | count=%s",
            current_user.id,
            len(notifications),
        )

        return notifications

    def mark_as_read(
        self,
        notification_id: UUID,
        current_user: User,
    ):

        notification = self.notification_repository.get_by_id(
            notification_id
        )

        if notification is None:
            logger.warning(
                "Notification not found "
                "| notification_id=%s | user_id=%s",
                notification_id,
                current_user.id,
            )

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Notification not found",
            )

        if notification.user_id != current_user.id:
            logger.warning(
                "Unauthorized notification access "
                "| notification_id=%s | user_id=%s",
                notification_id,
                current_user.id,
            )

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not allowed to access this notification",
            )

        notification.is_read = True

        self.notification_repository.save(notification)

        logger.info(
            "Notification marked as read "
            "| notification_id=%s | user_id=%s",
            notification.id,
            current_user.id,
        )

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
            logger.warning(
                "Notification delete failed: not found "
                "| notification_id=%s | user_id=%s",
                notification_id,
                current_user.id,
            )

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Notification not found",
            )

        if notification.user_id != current_user.id:
            logger.warning(
                "Unauthorized notification delete "
                "| notification_id=%s | user_id=%s",
                notification_id,
                current_user.id,
            )

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not allowed to delete this notification",
            )

        self.notification_repository.delete(notification)

        logger.info(
            "Notification deleted "
            "| notification_id=%s | user_id=%s",
            notification_id,
            current_user.id,
        )