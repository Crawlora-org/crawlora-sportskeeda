"""Typed Sportskeeda client for the Crawlora hosted API."""

from .platform import SportskeedaClient, AsyncSportskeedaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SportskeedaClient
AsyncClient = AsyncSportskeedaClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Sportskeeda'
PLATFORM = 'sportskeeda'
CONTRACT_REVISION = 'sha256:aba8a8f4e28d6c9ea832ac949397670c9da7ce1d8479a235c73f5d66e10cff9c'

__all__ = [
    "SportskeedaClient", "AsyncSportskeedaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
