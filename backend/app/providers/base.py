from abc import ABC, abstractmethod
from app.providers.schemas import ProviderRequest, ProviderResponse


class BaseLLMProvider(ABC):
    @abstractmethod
    async def generate(self, request: ProviderRequest) -> ProviderResponse:
        pass

    @abstractmethod
    async def health_check(self) -> bool:
        pass
