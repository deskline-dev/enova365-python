"""Deskline Enova365 SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineEnova365Client, BoundEnova365Consumer, __version__
from .async_client import AsyncBoundEnova365Consumer, AsyncDesklineEnova365Client
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundEnova365Consumer",
    "AsyncDesklineEnova365Client",
    "BoundEnova365Consumer",
    "DesklineEnova365Client",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]
