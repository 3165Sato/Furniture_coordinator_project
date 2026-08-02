STYLE_KEYWORDS = {
    "nordic": ["北欧", "ナチュラル", "シンプル", "スカンジナビア", "nordic", "natural"],
    "modern": ["モダン", "スタイリッシュ", "シック", "modern", "スリム"],
    "vintage": ["ヴィンテージ", "アンティーク", "レトロ", "vintage", "antique"],
    "japanese": ["和風", "和室", "畳", "木製", "無垢", "和モダン"],
    "industrial": ["インダストリアル", "スチール", "アイアン", "男前"],
    "natural": ["木目", "ウッド", "ウォールナット", "オーク", "パイン", "天然木"],
    "white": ["ホワイト", "白", "white"],
    "compact": ["コンパクト", "省スペース", "スリム", "一人暮らし"],
}


def extract_style_tags(product_name: str) -> list[str]:
    """
    商品名に含まれるキーワードを元にスタイルタグリストを返す。
    複数タグが付与される場合もある。最大5タグまで。
    """
    normalized_name = product_name.lower()
    tags: list[str] = []

    for tag, keywords in STYLE_KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in normalized_name:
                tags.append(tag)
                break

        if len(tags) >= 5:
            break

    return tags[:5]
