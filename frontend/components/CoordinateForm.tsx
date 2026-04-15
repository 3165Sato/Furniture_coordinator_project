"use client";

import { useState, useTransition } from "react";
import { useRouter } from "next/navigation";

const initialPrompt =
  "2LDK、夫婦2人暮らし、予算20万円。北欧ナチュラルで掃除しやすい部屋にしたい。";

export function CoordinateForm() {
  const router = useRouter();
  const [prompt, setPrompt] = useState(initialPrompt);
  const [isPending, startTransition] = useTransition();

  const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    startTransition(() => {
      router.push(`/result?q=${encodeURIComponent(prompt)}`);
    });
  };

  return (
    <form className="space-y-4" onSubmit={handleSubmit}>
      <label className="block space-y-2">
        <span className="text-sm font-medium text-black/70">
          予算・部屋サイズ・暮らし方・好みをまとめて入力
        </span>
        <textarea
          className="min-h-40 w-full rounded-[1.5rem] border border-black/10 bg-[#fffdf8] px-5 py-4 text-sm leading-7 outline-none transition focus:border-clay"
          value={prompt}
          onChange={(event) => setPrompt(event.target.value)}
          placeholder="例: 1LDK、二人暮らし、来客が多いのでダイニングを広めにしたい"
        />
      </label>
      <button
        className="inline-flex items-center justify-center rounded-full bg-clay px-6 py-3 text-sm font-semibold text-white transition hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-60"
        disabled={isPending || !prompt.trim()}
        type="submit"
      >
        {isPending ? "提案を準備中..." : "コーディネートを作成"}
      </button>
    </form>
  );
}
