"""
app/services/notification_service.py - Notification Service

NOTE: Full implementation in Phase 3.
"""

from app.extensions import db
from app.models import Notification
from datetime import datetime


class NotificationService:
    @staticmethod
    def create(user_id: int, message: str, notification_type: str = 'info'):
        """Create and persist a notification for a user."""
        notification = Notification(
            title=notification_type.capitalize(),
            message=message,
            notification_type=notification_type,
            user_id=user_id
        )
        db.session.add(notification)
        db.session.commit()
        return notification

    @staticmethod
    def get_unread_for_user(user_id: int) -> list:
        """Return all unread notifications for a user."""
        return Notification.query.filter_by(user_id=user_id, is_read=False).order_by(Notification.created_at.desc()).all()

    @staticmethod
    def mark_all_read(user_id: int):
        """Mark all notifications as read for a user."""
        notifications = Notification.query.filter_by(user_id=user_id, is_read=False).all()
        for item in notifications:
            item.is_read = True
            item.read_at = datetime.utcnow()
        db.session.commit()
        return len(notifications)
