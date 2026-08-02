"""
実行方法：
  cd backend
  python -m app.batch.fetch_products
  python -m app.batch.fetch_products --category sofa
  python -m app.batch.fetch_products --dry-run
"""

import argparse
import asyncio
import logging
from collections.abc import Sequence
from typing import TypedDict

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal
from app.db.models import Product
from app.services.rakuten_client import fetch_products_by_genre, parse_product
from app.services.style_tagger import extract_style_tags

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


class CategoryConfig(TypedDict):
    category: str
    genre_id: str
    limit: int


CATEGORY_CONFIG: list[CategoryConfig] = [
    {"category": "sofa", "genre_id": "558929", "limit": 30},
    {"category": "table", "genre_id": "558943", "limit": 30},
    {"category": "lighting", "genre_id": "559003", "limit": 20},
    {"category": "shelf", "genre_id": "558964", "limit": 20},
    {"category": "chair", "genre_id": "558930", "limit": 20},
    {"category": "bed", "genre_id": "558931", "limit": 20},
]


class BatchResult(TypedDict):
    fetched: int
    inserted: int
    updated: int
    skipped: int


async def _upsert_product(session: AsyncSession, product_data: dict) -> str:
    """商品を upsert し、新規追加か更新かを返す。"""
    existing = await session.scalar(
        select(Product.id)
        .where(Product.source == product_data["source"])
        .where(Product.external_id == product_data["external_id"])
        .limit(1)
    )

    insert_stmt = insert(Product).values(**product_data)
    upsert_stmt = insert_stmt.on_conflict_do_update(
        index_elements=["source", "external_id"],
        set_={
            "price": insert_stmt.excluded.price,
            "in_stock": insert_stmt.excluded.in_stock,
        },
    )
    await session.execute(upsert_stmt)
    return "updated" if existing is not None else "inserted"


async def fetch_and_save(category: str, genre_id: str, limit: int, dry_run: bool) -> BatchResult:
    """
    1カテゴリ分の商品を取得してDBに保存する。
    - 楽天APIから商品取得
    - parse_product() で変換
    - extract_style_tags() でタグ付与
    - (source, external_id) が既存の場合は price と in_stock のみ更新（upsert）
    - dry_run=True の場合は取得件数をログ出力するだけでDBには保存しない
    - 処理結果をログ出力する
    """
    logger.info("カテゴリ '%s' の取得を開始します。", category)
    raw_items = await fetch_products_by_genre(genre_id=genre_id, hits=limit)

    result: BatchResult = {
        "fetched": len(raw_items),
        "inserted": 0,
        "updated": 0,
        "skipped": 0,
    }

    if dry_run:
        logger.info(
            "dry-run: category=%s fetched=%s inserted=0 updated=0 skipped=0",
            category,
            result["fetched"],
        )
        return result

    async with AsyncSessionLocal() as session:
        for item in raw_items:
            try:
                product_data = parse_product(item, category)
                product_data["style_tags"] = extract_style_tags(product_data["name"])
                status = await _upsert_product(session, product_data)

                if status == "inserted":
                    result["inserted"] += 1
                else:
                    result["updated"] += 1
            except Exception as error:
                result["skipped"] += 1
                item_code = item.get("itemCode", "unknown")
                logger.exception(
                    "商品の処理中にエラーが発生したためスキップします: category=%s itemCode=%s error=%s",
                    category,
                    item_code,
                    error,
                )

        await session.commit()

    logger.info(
        "完了: category=%s fetched=%s inserted=%s updated=%s skipped=%s",
        category,
        result["fetched"],
        result["inserted"],
        result["updated"],
        result["skipped"],
    )
    return result


def _resolve_targets(category: str | None) -> Sequence[CategoryConfig]:
    """対象カテゴリ一覧を解決する。"""
    if category is None:
        return CATEGORY_CONFIG

    for config in CATEGORY_CONFIG:
        if config["category"] == category:
            return [config]

    valid_categories = ", ".join(item["category"] for item in CATEGORY_CONFIG)
    raise ValueError(f"不正な category です。利用可能: {valid_categories}")


async def main() -> None:
    """
    argparse でオプションを受け取り、
    --category 指定がある場合は該当カテゴリのみ処理する。
    指定がない場合は全カテゴリを順番に処理する。
    全カテゴリ完了後に合計件数をサマリー表示する。
    """
    parser = argparse.ArgumentParser(description="楽天APIから商品を取得してDBへ保存します。")
    parser.add_argument("--category", type=str, help="処理対象カテゴリを指定します。")
    parser.add_argument("--dry-run", action="store_true", help="DB保存を行わず件数だけ確認します。")
    args = parser.parse_args()

    targets = _resolve_targets(args.category)

    total_fetched = 0
    total_inserted = 0
    total_updated = 0
    total_skipped = 0

    for config in targets:
        batch_result = await fetch_and_save(
            category=config["category"],
            genre_id=config["genre_id"],
            limit=config["limit"],
            dry_run=args.dry_run,
        )
        total_fetched += batch_result["fetched"]
        total_inserted += batch_result["inserted"]
        total_updated += batch_result["updated"]
        total_skipped += batch_result["skipped"]

    logger.info(
        "サマリー: fetched=%s inserted=%s updated=%s skipped=%s dry_run=%s",
        total_fetched,
        total_inserted,
        total_updated,
        total_skipped,
        args.dry_run,
    )


if __name__ == "__main__":
    asyncio.run(main())
