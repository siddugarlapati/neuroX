import logging
import httpx
from fastapi import HTTPException
from core.config import settings

logger = logging.getLogger(__name__)

class LLMService:
    async def generate_response(self, prompt: str) -> str:
        url = f"{settings.OLLAMA_BASE_URL.rstrip('/')}/api/generate"
        payload = {"model": settings.OLLAMA_MODEL, "prompt": prompt, "stream": False}
        try:
            async with httpx.AsyncClient(timeout=settings.OLLAMA_TIMEOUT_SECONDS) as client:
                response = await client.post(url, json=payload)
                response.raise_for_status()
                data = response.json()
            result = data.get("response") if isinstance(data, dict) else None
            if not isinstance(result, str) or not result.strip():
                raise ValueError("Missing model response")
            return result.strip()
        except (httpx.TimeoutException, httpx.ConnectError):
            logger.warning("Ollama unavailable")
            raise HTTPException(status_code=503, detail="Model service unavailable") from None
        except (httpx.HTTPError, ValueError):
            logger.warning("Ollama returned an invalid response")
            raise HTTPException(status_code=502, detail="Model service error") from None
