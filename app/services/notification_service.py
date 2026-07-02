"""
app/services/notification_service.py - Notification Service

NOTE: Full implementation in Phase 3.
"""

from app.extensions import db


class NotificationService:
    @staticmethod
    def create(user_id: int, message: str, notification_type: str = 'info'):
        """Create and persist a notification for a user."""
        raise NotImplementedError("NotificationService.create – Phase 3")

    @staticmethod
    def get_unread_for_user(user_id: int) -> list:
        """Return all unread notifications for a user."""
        raise NotImplementedError("NotificationService.get_unread_for_user – Phase 3")

    @staticmethod
    def mark_all_read(user_id: int):
        """Mark all notifications as read for a user."""
        raise NotImplementedError("NotificationService.mark_all_read – Phase 3")
