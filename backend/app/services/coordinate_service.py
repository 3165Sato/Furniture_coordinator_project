from app.services.embedding import EmbeddingService
from app.services.llm_client import LLMClient


class CoordinateService:
    def __init__(self) -> None:
        self.llm_client = LLMClient()
        self.embedding_service = EmbeddingService()

    async def generate(self, prompt: str) -> dict[str, object]:
        _embedding = await self.embedding_service.embed_text(prompt)
        summary = await self.llm_client.generate_summary(prompt)
        products = await self.list_products()

        return {
            "summary": summary,
            "products": products,
        }

    async def list_products(self) -> list[dict[str, object]]:
        return [
            {
                "id": 1,
                "name": "オーク材ダイニングテーブル",
                "category": "table",
                "price": 49800,
                "score": 93,
                "reason": "木目が柔らかく、ナチュラル系の空間で主役になりやすい定番テーブルです。",
                "url": "https://example.com/table",
            },
            {
                "id": 2,
                "name": "脚付きファブリックソファ",
                "category": "sofa",
                "price": 65800,
                "score": 89,
                "reason": "床が見えて圧迫感を抑えやすく、掃除ロボットも通しやすい形状です。",
                "url": "https://example.com/sofa",
            },
            {
                "id": 3,
                "name": "収納付きサイドボード",
                "category": "storage",
                "price": 32800,
                "score": 87,
                "reason": "生活感の出やすい小物を隠しつつ、ディスプレイ棚としても使えます。",
                "url": "https://example.com/storage",
            },
        ]
