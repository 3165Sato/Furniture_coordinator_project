# furniture-coordinator

自然言語の条件から、保存済みの楽天商品データを使って家具コーディネートを提案するプロジェクトです。

## 構成

```text
furniture-coordinator/
├── frontend/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   └── result/page.tsx
│   ├── components/
│   │   ├── CoordinateForm.tsx
│   │   └── CoordinateResult.tsx
│   ├── lib/api.ts
│   ├── types/index.ts
│   ├── .env.local.example
│   ├── next.config.ts
│   ├── tailwind.config.ts
│   └── package.json
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/v1/
│   │   │   ├── coordinate.py
│   │   │   └── products.py
│   │   ├── services/
│   │   │   ├── llm_client.py
│   │   │   ├── embedding.py
│   │   │   └── coordinate_service.py
│   │   ├── db/
│   │   │   ├── database.py
│   │   │   └── models.py
│   │   └── core/config.py
│   ├── .env.example
│   ├── requirements.txt
│   └── Dockerfile
└── README.md
```

## フロントエンド

- Next.js 14 App Router ベース
- トップページに自然言語入力フォームを配置
- 結果ページで提案要約と商品カード一覧を表示
- API 未接続時でも仮データで UI を確認可能

## バックエンド

- FastAPI ベース
- `POST /api/v1/coordinate` でコーディネート提案を返却
- `GET /api/v1/products` で商品候補一覧を返却
- LLM クライアント、Embedding、座組みサービス、DB 設定を分離

## 起動方法

### frontend

```bash
cd frontend
pnpm install
pnpm dev
```

### backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 補足

- `frontend/app/globals.css`、`frontend/tsconfig.json`、`frontend/postcss.config.mjs`、`frontend/next-env.d.ts` は Next.js と Tailwind を実際に動かすための補助ファイルです。
- 現在の API はスタブ実装です。次の段階では Supabase 実接続、楽天商品取得、LLM 推論の本実装に進めます。
