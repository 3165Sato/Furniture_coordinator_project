# furniture-coordinator

自然言語で予算、ライフスタイル、部屋サイズ、好みのテイストを入力すると、保存済みの商品データをもとに AI が家具コーディネートを提案するアプリです。フロントエンドは Next.js、バックエンドは FastAPI、データ保存先は Supabase を想定しています。

## プロジェクト概要

- `frontend/`: Next.js 14 App Router による入力 UI と結果表示
- `backend/`: FastAPI による API、LLM 呼び分け、DB 接続設定
- `backend/app/services/llm_client.py`: `LLM_PROVIDER` に応じて Claude または Ollama を利用

## ローカル開発の起動手順

### frontend

```bash
cd frontend
pnpm install
pnpm dev
```

通常は `http://localhost:3000` で起動します。

### backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

通常は `http://localhost:8000` で起動します。  
死活確認は `GET /health`、アプリ用 API は `/api/v1` 配下です。

## 環境変数の設定方法

### frontend

`frontend/.env.local.example` を参考に `frontend/.env.local` を作成し、バックエンド URL を設定します。

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### backend

`backend/.env.example` を参考に `backend/.env` を作成し、使用する LLM と接続先を設定します。

```env
LLM_PROVIDER=local
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma3:27b
ANTHROPIC_API_KEY=
CLAUDE_MODEL=claude-haiku-4-5-20251001
OPENAI_API_KEY=
SUPABASE_URL=
SUPABASE_KEY=
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/furniture_coordinator
```

## 補足

- シークレット情報はすべて環境変数経由で管理します。
- 開発中の CORS は `http://localhost:3000` を許可しています。
- フロントエンドの API クライアントは `frontend/lib/api.ts` に集約しています。
