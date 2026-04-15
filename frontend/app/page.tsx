import { CoordinateForm } from "@/components/CoordinateForm";

export default function HomePage() {
  return (
    <main className="min-h-screen px-6 py-10 md:px-10">
      <div className="mx-auto grid max-w-6xl gap-8 lg:grid-cols-[1.15fr_0.85fr]">
        <section className="rounded-[2rem] border border-black/5 bg-white/80 p-8 shadow-card backdrop-blur md:p-12">
          <p className="text-sm uppercase tracking-[0.25em] text-black/45">
            Furniture Coordinator
          </p>
          <h1 className="mt-5 max-w-3xl text-4xl font-semibold leading-tight md:text-6xl">
            暮らしの条件を言葉で伝えるだけで、
            実在家具から部屋づくりを提案する
          </h1>
          <p className="mt-5 max-w-2xl text-base leading-7 text-black/65">
            予算、家族構成、部屋サイズ、好みのテイストを自然文で入力すると、
            保存済みの商品データと AI を使ってコーディネート案を返します。
          </p>
          <div className="mt-8">
            <CoordinateForm />
          </div>
        </section>

        <aside className="rounded-[2rem] border border-black/5 bg-[#f0e9dc] p-8 shadow-card">
          <p className="text-sm font-semibold text-clay">入力例</p>
          <div className="mt-4 space-y-4 text-sm leading-7 text-black/75">
            <p>
              2LDK、夫婦2人暮らし。予算20万円。北欧ナチュラルで掃除しやすく、観葉植物が映える部屋にしたい。
            </p>
            <p>
              ワンルーム8畳で在宅勤務中心。ソファは小さめで、仕事に集中できるデスク環境を優先したい。
            </p>
          </div>
          <div className="mt-8 rounded-[1.5rem] bg-white/80 p-5">
            <p className="text-sm font-semibold">この初期構成でできること</p>
            <ul className="mt-3 space-y-2 text-sm text-black/70">
              <li>自然言語入力フォームから結果ページへ遷移</li>
              <li>FastAPI への問い合わせを一箇所で管理</li>
              <li>商品一覧と提案理由の表示土台を先に確保</li>
            </ul>
          </div>
        </aside>
      </div>
    </main>
  );
}
