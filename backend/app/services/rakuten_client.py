import asyncio

import httpx

from app.core.config import settings

RAKUTEN_API_BASE = "https://app.rakuten.co.jp/services/api/IchibaItem/Search/20170706"


async def fetch_products_by_genre(
    genre_id: str,
    page: int = 1,
    hits: int = 30,
) -> list[dict]:
    """
    楽天商品検索APIでジャンルIDを指定して商品を取得する。
    - applicationId は settings.RAKUTEN_APP_ID から取得
    - パラメータ：genreId, hits, page, imageFlag=1, availability=1
    - レスポンスの Items リストを返す
    - httpx.AsyncClient でリクエスト（タイムアウト30秒）
    - レート制限対応として1リクエストごとに1秒待機する
    """
    params = {
        "applicationId": settings.rakuten_app_id,
        "genreId": genre_id,
        "hits": hits,
        "page": page,
        "imageFlag": 1,
        "availability": 1,
        "format": "json",
    }

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(RAKUTEN_API_BASE, params=params)
        response.raise_for_status()
        payload = response.json()

    await asyncio.sleep(1)

    items = payload.get("Items", [])
    if not isinstance(items, list):
        raise RuntimeError("楽天APIレスポンスの Items が配列ではありません。")

    normalized_items: list[dict] = []
    for item_wrapper in items:
        if isinstance(item_wrapper, dict):
            item = item_wrapper.get("Item", item_wrapper)
            if isinstance(item, dict):
                normalized_items.append(item)

    return normalized_items


def parse_product(item: dict, category: str) -> dict:
    """
    楽天APIのレスポンス1件をProductモデルに合わせた辞書に変換する。
    """
    image_url = None
    medium_image_urls = item.get("mediumImageUrls", [])
    if isinstance(medium_image_urls, list) and medium_image_urls:
        first_image = medium_image_urls[0]
        if isinstance(first_image, dict):
            image_value = first_image.get("imageUrl")
            if isinstance(image_value, str) and image_value:
                image_url = image_value

    item_code = item.get("itemCode")
    item_name = item.get("itemName")
    item_price = item.get("itemPrice")
    item_url = item.get("itemUrl")

    if not isinstance(item_code, str) or not item_code:
        raise ValueError("itemCode が不正です。")
    if not isinstance(item_name, str) or not item_name:
        raise ValueError("itemName が不正です。")
    if not isinstance(item_price, int):
        raise ValueError("itemPrice が不正です。")
    if not isinstance(item_url, str) or not item_url:
        raise ValueError("itemUrl が不正です。")

    return {
        "external_id": item_code,
        "name": item_name[:255],
        "price": item_price,
        "image_url": image_url,
        "product_url": item_url,
        "source": "rakuten",
        "category": category,
        "style_tags": [],
        "in_stock": True,
    }
