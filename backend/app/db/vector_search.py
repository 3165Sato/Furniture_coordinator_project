from collections import defaultdict

from pgvector.sqlalchemy import Vector
from sqlalchemy import Select, literal, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Product


async def search_similar_products(
    query_embedding: list[float],
    category: str | None = None,
    max_price: int | None = None,
    limit_per_category: int = 3,
    db: AsyncSession | None = None,
) -> list[Product]:
    """
    ベクトル類似検索で家具候補を取得する。
    1. price・in_stock・category でハードフィルタ
    2. embedding のコサイン類似度で上位を取得
    3. カテゴリごとに limit_per_category 件に絞る
    """
    if db is None:
        raise ValueError("AsyncSession を db 引数に渡してください。")

    query_vector = literal(query_embedding, type_=Vector(1536))
    cosine_distance = Product.embedding.op("<=>")(query_vector)

    statement: Select[tuple[Product]] = (
        select(Product)
        .where(Product.in_stock.is_(True))
        .where(Product.embedding.is_not(None))
        .order_by(cosine_distance.asc())
    )

    if category is not None:
        statement = statement.where(Product.category == category)

    if max_price is not None:
        statement = statement.where(Product.price <= max_price)

    # カテゴリごとの取りこぼしを避けるため、必要数より広めに取得する
    fetch_limit = limit_per_category if category is not None else limit_per_category * 20
    statement = statement.limit(fetch_limit)

    result = await db.execute(statement)
    products = result.scalars().all()

    if category is not None:
        return products[:limit_per_category]

    grouped_count: dict[str, int] = defaultdict(int)
    limited_products: list[Product] = []

    for product in products:
        if grouped_count[product.category] >= limit_per_category:
            continue

        grouped_count[product.category] += 1
        limited_products.append(product)

    return limited_products
