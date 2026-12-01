import asyncio
import random
import time
import logging
from app.providers.errors import ProviderError, RateLimitError, TimeoutError

logger = logging.getLogger(__name__)


async def retry_with_backoff(coro_func, max_retries: int = 2, base_delay: float = 1.0):
    retries = 0
    while True:
        try:
            return await coro_func()
        except ProviderError as exc:
            if not exc.retryable or retries >= max_retries:
                raise
            retries += 1
            delay = base_delay * (2 ** (retries - 1)) + random.uniform(0, 0.5)
            logger.warning(f"Provider request failed ({exc}). Retrying attempt {retries}/{max_retries} in {delay:.2f}s...")
            await asyncio.sleep(delay)
        except Exception as exc:
            if retries >= max_retries:
                raise
            retries += 1
            delay = base_delay * (2 ** (retries - 1)) + random.uniform(0, 0.5)
            logger.warning(f"Unexpected provider error ({exc}). Retrying attempt {retries}/{max_retries} in {delay:.2f}s...")
            await asyncio.sleep(delay)
