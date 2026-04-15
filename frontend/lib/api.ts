import type { CoordinateResponse } from "@/types";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export async function requestCoordinate(prompt: string): Promise<CoordinateResponse> {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/coordinate`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ prompt }),
      cache: "no-store"
    });

    if (!response.ok) {
      throw new Error("Failed to generate coordinate");
    }

    return (await response.json()) as CoordinateResponse;
  } catch {
    return {
      summary:
        "バックエンド未接続時でも画面確認できるよう、仮のコーディネート結果を表示しています。",
      products: [
        {
          id: 1,
          name: "オーク材ダイニングテーブル",
          category: "table",
          price: 49800,
          score: 93,
          reason: "ナチュラルな木目で空間の中心になりやすく、北欧テイストと相性が良いです。",
          url: "https://example.com/table"
        },
        {
          id: 2,
          name: "脚付きファブリックソファ",
          category: "sofa",
          price: 65800,
          score: 89,
          reason: "床が見えやすく掃除しやすい形状で、圧迫感を抑えやすいサイズ感です。",
          url: "https://example.com/sofa"
        },
        {
          id: 3,
          name: "ワーク対応サイドボード",
          category: "storage",
          price: 32800,
          score: 87,
          reason: "収納とディスプレイを両立しやすく、生活感を隠しながら植物も飾れます。",
          url: "https://example.com/storage"
        }
      ]
    };
  }
}
