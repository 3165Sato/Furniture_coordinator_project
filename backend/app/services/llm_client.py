from anthropic import AsyncAnthropic
import httpx

from app.core.config import settings


async def generate_coordinate(system_prompt: str, user_prompt: str) -> str:
    """LLM_PROVIDER に応じて Claude API または ollama を呼び分ける。"""
    if settings.llm_provider == "claude":
        if not settings.anthropic_api_key:
            raise RuntimeError("ANTHROPIC_API_KEY が設定されていません。")

        client = AsyncAnthropic(api_key=settings.anthropic_api_key)
        response = await client.messages.create(
            model=settings.claude_model,
            system=system_prompt,
            max_tokens=1200,
            messages=[
                {
                    "role": "user",
                    "content": user_prompt,
                }
            ],
        )

        text_blocks = [
            block.text
            for block in response.content
            if getattr(block, "type", None) == "text"
        ]
        return "\n".join(text_blocks).strip()

    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(
            f"{settings.ollama_base_url}/api/chat",
            json={
                "model": settings.ollama_model,
                "stream": False,
                "messages": [
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": user_prompt,
                    },
                ],
            },
        )
        response.raise_for_status()
        payload = response.json()

    message = payload.get("message")
    if not isinstance(message, dict):
        raise RuntimeError("ollama のレスポンス形式が想定と異なります。")

    content = message.get("content")
    if not isinstance(content, str):
        raise RuntimeError("ollama のレスポンステキストを取得できませんでした。")

    return content.strip()
