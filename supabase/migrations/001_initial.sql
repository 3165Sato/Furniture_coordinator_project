-- pgvector 拡張を有効化する
CREATE EXTENSION IF NOT EXISTS vector;

-- products テーブルを作成する
CREATE TABLE IF NOT EXISTS products (
    id UUID PRIMARY KEY,
    source VARCHAR(20) NOT NULL,
    external_id VARCHAR(255) NOT NULL,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    category VARCHAR(50) NOT NULL,
    style_tags TEXT[] NOT NULL DEFAULT ARRAY[]::TEXT[],
    image_url TEXT,
    product_url TEXT NOT NULL,
    in_stock BOOLEAN NOT NULL DEFAULT TRUE,
    embedding VECTOR(1536),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_products_source_external_id UNIQUE (source, external_id)
);

-- coordinate_requests テーブルを作成する
CREATE TABLE IF NOT EXISTS coordinate_requests (
    id UUID PRIMARY KEY,
    user_input TEXT NOT NULL,
    parsed_conditions JSONB NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- coordinate_results テーブルを作成する
CREATE TABLE IF NOT EXISTS coordinate_results (
    id UUID PRIMARY KEY,
    request_id UUID NOT NULL REFERENCES coordinate_requests(id) ON DELETE CASCADE,
    selected_product_ids UUID[] NOT NULL,
    overall_reason TEXT NOT NULL,
    item_reasons JSONB NOT NULL,
    total_price INTEGER NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- products.category への通常インデックス
CREATE INDEX IF NOT EXISTS idx_products_category ON products (category);

-- products.price への通常インデックス
CREATE INDEX IF NOT EXISTS idx_products_price ON products (price);

-- products.embedding へのベクトル検索インデックス
CREATE INDEX IF NOT EXISTS idx_products_embedding_ivfflat
ON products
USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 100);
