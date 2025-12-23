from functools import wraps
from datetime import datetime, timedelta
from fastapi import HTTPException, status
import time

# In-memory storage for rate limiting (in production, use Redis or similar)
rate_limits = {}

def rate_limit(max_calls: int, time_window: int):
    """
    Rate limiting decorator
    :param max_calls: Maximum number of calls allowed
    :param time_window: Time window in seconds
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Get client identifier (in a real app, this might be IP address or user ID)
            # For simplicity, we'll use a generic identifier
            client_id = "global"  # In a real implementation, extract from request

            current_time = time.time()
            window_start = current_time - time_window

            # Initialize client record if not exists
            if client_id not in rate_limits:
                rate_limits[client_id] = []

            # Remove old requests outside the time window
            rate_limits[client_id] = [
                req_time for req_time in rate_limits[client_id]
                if req_time > window_start
            ]

            # Check if limit exceeded
            if len(rate_limits[client_id]) >= max_calls:
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Rate limit exceeded"
                )

            # Add current request
            rate_limits[client_id].append(current_time)

            # Call the original function
            return await func(*args, **kwargs)

        return wrapper
    return decorator