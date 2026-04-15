import type { CoordinateResponse } from "@/types";

type CoordinateResultProps = {
  result: CoordinateResponse;
};

export function CoordinateResult({ result }: CoordinateResultProps) {
  return (
    <section className="space-y-6">
      <div className="rounded-[2rem] border border-black/5 bg-white/85 p-8 shadow-card">
        <p className="text-sm font-semibold text-clay">AI 提案の要約</p>
        <p className="mt-4 text-base leading-8 text-black/80">{result.summary}</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {result.products.map((product) => (
          <article
            key={product.id}
            className="rounded-[1.75rem] border border-black/5 bg-white/85 p-6 shadow-card"
          >
            <div className="flex items-start justify-between gap-4">
              <div>
                <p className="text-xs uppercase tracking-[0.2em] text-black/40">
                  {product.category}
                </p>
                <h2 className="mt-2 text-lg font-semibold">{product.name}</h2>
              </div>
              <span className="rounded-full bg-[#edf2e7] px-3 py-1 text-xs font-medium text-[#49563f]">
                {product.score}%
              </span>
            </div>
            <p className="mt-4 text-sm leading-7 text-black/65">{product.reason}</p>
            <div className="mt-6 flex items-center justify-between">
              <p className="text-base font-semibold">¥{product.price.toLocaleString("ja-JP")}</p>
              <a
                className="text-sm font-medium text-clay"
                href={product.url}
                rel="noreferrer"
                target="_blank"
              >
                商品を見る
              </a>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
