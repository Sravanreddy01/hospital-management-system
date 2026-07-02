"""
app/utils/helpers.py - Helper Functions

General-purpose utility helpers used across the application.
"""

import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import current_app


def allowed_file(filename: str) -> bool:
    """
    Check whether an uploaded file has an allowed extension.

    Args:
        filename (str): Original filename from the upload.

    Returns:
        bool: True if the extension is allowed, False otherwise.
    """
    allowed = current_app.config.get('ALLOWED_EXTENSIONS', set())
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed


def save_uploaded_file(file, subfolder: str = '') -> str:
    """
    Save an uploaded file to the configured upload folder.

    Args:
        file: Werkzeug FileStorage object from request.files.
        subfolder (str): Optional sub-folder inside UPLOAD_FOLDER.

    Returns:
        str: Relative path of the saved file.
    """
    upload_root = current_app.config.get('UPLOAD_FOLDER', 'uploads')
    target_dir = os.path.join(upload_root, subfolder)
    os.makedirs(target_dir, exist_ok=True)

    ext = file.filename.rsplit('.', 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    safe_name = secure_filename(unique_name)
    file_path = os.path.join(target_dir, safe_name)
    file.save(file_path)

    return os.path.join(subfolder, safe_name).replace('\\', '/')


def format_date(dt: datetime, fmt: str = '%d %b %Y') -> str:
    """
    Format a datetime object as a human-readable date string.

    Args:
        dt (datetime): The datetime to format.
        fmt (str): strftime format string.

    Returns:
        str: Formatted date string, or empty string if dt is None.
    """
    if dt is None:
        return ''
    return dt.strftime(fmt)


def format_currency(amount: float, symbol: str = '₹') -> str:
    """
    Format a numeric amount as a currency string.

    Args:
        amount (float): Monetary value.
        symbol (str): Currency symbol prefix.

    Returns:
        str: Formatted currency string (e.g. '₹1,234.56').
    """
    if amount is None:
        return f'{symbol}0.00'
    return f'{symbol}{amount:,.2f}'


def paginate_query(query, page: int, per_page: int = None):
    """
    Apply pagination to a SQLAlchemy query.

    Args:
        query: SQLAlchemy Query object.
        page (int): Current page number (1-indexed).
        per_page (int): Items per page (defaults to ITEMS_PER_PAGE config).

    Returns:
        Pagination: SQLAlchemy Pagination object.
    """
    if per_page is None:
        per_page = current_app.config.get('ITEMS_PER_PAGE', 10)
    return query.paginate(page=page, per_page=per_page, error_out=False)


def generate_invoice_number() -> str:
    """
    Generate a unique invoice number with a date prefix.

    Returns:
        str: Invoice number in the format 'INV-YYYYMMDD-XXXXXXXX'.
    """
    date_part = datetime.utcnow().strftime('%Y%m%d')
    unique_part = uuid.uuid4().hex[:8].upper()
    return f'INV-{date_part}-{unique_part}'
