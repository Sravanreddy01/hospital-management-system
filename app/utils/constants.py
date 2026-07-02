"""
app/utils/constants.py - Application-Wide Constants

Centralised constants used throughout the Hospital Management System.
"""

# ─── User Roles ───────────────────────────────────────────────────────────────
ROLE_ADMIN = 'admin'
ROLE_DOCTOR = 'doctor'
ROLE_PATIENT = 'patient'
ROLE_STAFF = 'staff'

ALL_ROLES = [ROLE_ADMIN, ROLE_DOCTOR, ROLE_PATIENT, ROLE_STAFF]

# ─── Appointment Status ───────────────────────────────────────────────────────
APPOINTMENT_STATUS_SCHEDULED = 'scheduled'
APPOINTMENT_STATUS_CONFIRMED = 'confirmed'
APPOINTMENT_STATUS_CANCELLED = 'cancelled'
APPOINTMENT_STATUS_COMPLETED = 'completed'
APPOINTMENT_STATUS_NO_SHOW = 'no_show'

APPOINTMENT_STATUSES = [
    APPOINTMENT_STATUS_SCHEDULED,
    APPOINTMENT_STATUS_CONFIRMED,
    APPOINTMENT_STATUS_CANCELLED,
    APPOINTMENT_STATUS_COMPLETED,
    APPOINTMENT_STATUS_NO_SHOW,
]

# ─── Payment Status ───────────────────────────────────────────────────────────
PAYMENT_STATUS_PENDING = 'pending'
PAYMENT_STATUS_PAID = 'paid'
PAYMENT_STATUS_PARTIAL = 'partial'
PAYMENT_STATUS_REFUNDED = 'refunded'
PAYMENT_STATUS_CANCELLED = 'cancelled'

PAYMENT_STATUSES = [
    PAYMENT_STATUS_PENDING,
    PAYMENT_STATUS_PAID,
    PAYMENT_STATUS_PARTIAL,
    PAYMENT_STATUS_REFUNDED,
    PAYMENT_STATUS_CANCELLED,
]

# ─── Lab Request / Report Status ─────────────────────────────────────────────
LAB_STATUS_PENDING = 'pending'
LAB_STATUS_IN_PROGRESS = 'in_progress'
LAB_STATUS_COMPLETED = 'completed'
LAB_STATUS_CANCELLED = 'cancelled'

LAB_STATUSES = [
    LAB_STATUS_PENDING,
    LAB_STATUS_IN_PROGRESS,
    LAB_STATUS_COMPLETED,
    LAB_STATUS_CANCELLED,
]

# ─── Room Types ───────────────────────────────────────────────────────────────
ROOM_TYPE_GENERAL = 'general'
ROOM_TYPE_PRIVATE = 'private'
ROOM_TYPE_SEMI_PRIVATE = 'semi_private'
ROOM_TYPE_ICU = 'icu'
ROOM_TYPE_EMERGENCY = 'emergency'
ROOM_TYPE_OPERATION = 'operation'

ROOM_TYPES = [
    ROOM_TYPE_GENERAL,
    ROOM_TYPE_PRIVATE,
    ROOM_TYPE_SEMI_PRIVATE,
    ROOM_TYPE_ICU,
    ROOM_TYPE_EMERGENCY,
    ROOM_TYPE_OPERATION,
]

# ─── Blood Groups ─────────────────────────────────────────────────────────────
BLOOD_GROUPS = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

# ─── Gender Options ───────────────────────────────────────────────────────────
GENDER_MALE = 'male'
GENDER_FEMALE = 'female'
GENDER_OTHER = 'other'

GENDERS = [GENDER_MALE, GENDER_FEMALE, GENDER_OTHER]

# ─── Notification Types ───────────────────────────────────────────────────────
NOTIFICATION_INFO = 'info'
NOTIFICATION_SUCCESS = 'success'
NOTIFICATION_WARNING = 'warning'
NOTIFICATION_ERROR = 'error'

NOTIFICATION_TYPES = [
    NOTIFICATION_INFO,
    NOTIFICATION_SUCCESS,
    NOTIFICATION_WARNING,
    NOTIFICATION_ERROR,
]

# ─── Pagination ───────────────────────────────────────────────────────────────
DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100

# ─── File Upload ──────────────────────────────────────────────────────────────
ALLOWED_IMAGE_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'webp'}
ALLOWED_DOCUMENT_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt'}
ALLOWED_EXTENSIONS = ALLOWED_IMAGE_EXTENSIONS | ALLOWED_DOCUMENT_EXTENSIONS

# ─── Date / Time Formats ──────────────────────────────────────────────────────
DATE_FORMAT = '%d %b %Y'             # e.g. "01 Jan 2025"
DATETIME_FORMAT = '%d %b %Y %H:%M'   # e.g. "01 Jan 2025 14:30"
TIME_FORMAT = '%H:%M'                # e.g. "14:30"
