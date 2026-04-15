from app.core.config import settings


class LLMClient:
    def __init__(self) -> None:
        self.provider = "claude" if settings.claude_api_key else "ollama"

    async def generate_summary(self, prompt: str) -> str:
        if self.provider == "claude":
            return (
                "Claude を使う本番構成を想定した要約です。"
                f" 入力条件「{prompt}」をもとに、統一感と生活導線を重視して候補を選定しました。"
            )

        return (
            "Ollama を使うローカル構成を想定した要約です。"
            f" 入力条件「{prompt}」から、予算と使い勝手のバランスを重視して候補を選定しました。"
        )
