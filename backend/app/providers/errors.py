class ProviderError(Exception):
    def __init__(self, message: str, provider: str, retryable: bool = False, details: dict | None = None):
        super().__init__(message)
        self.provider = provider
        self.retryable = retryable
        self.details = details or {}


class RateLimitError(ProviderError):
    pass


class SafetyBlockedError(ProviderError):
    pass


class InvalidResponseError(ProviderError):
    pass


class TimeoutError(ProviderError):
    pass
