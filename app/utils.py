"""
Utility functions for validation and security
"""
import hmac
import hashlib
from typing import Optional, Dict, Any


def validate_webhook_data(data: Any) -> Optional[Dict]:
    """
    Validate and sanitize webhook data.

    Args:
        data: Raw webhook data

    Returns:
        Validated dictionary or None if invalid
    """
    if data is None:
        return None

    # If it's already a dict, return it
    if isinstance(data, dict):
        return data

    # If it's a string, wrap it in a dict
    if isinstance(data, str):
        return {"message": data}

    return None


def secure_compare(a: str, b: str) -> bool:
    """
    Timing-attack resistant string comparison.

    Args:
        a: First string
        b: Second string

    Returns:
        True if strings are equal
    """
    return hmac.compare_digest(a, b)


def sanitize_log_data(data: dict, max_length: int = 100) -> str:
    """
    Sanitize data for logging (truncate, remove sensitive info).

    Args:
        data: Data to sanitize
        max_length: Maximum length of output

    Returns:
        Sanitized string representation
    """
    # Create a safe copy
    safe_data = {}

    for key, value in data.items():
        if key.lower() in ['password', 'secret', 'token', 'key']:
            safe_data[key] = "***REDACTED***"
        else:
            safe_data[key] = value

    result = str(safe_data)

    if len(result) > max_length:
        result = result[:max_length] + "..."

    return result
