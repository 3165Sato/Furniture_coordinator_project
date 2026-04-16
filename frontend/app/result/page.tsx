import { CoordinateResult } from "@/components/CoordinateResult";
import { requestCoordinate } from "@/lib/api";

type ResultPageProps = {
  searchParams?: {
    q?: string;
  };
};

export default async function ResultPage({ searchParams }: ResultPageProps) {
  const prompt = searchParams?.q?.trim() || "一人暮らし向けのナチュラルな部屋";
  const result = await requestCoordinate({ prompt });

  return (
    <main className="min-h-screen px-6 py-10 md:px-10">
      <div className="mx-auto max-w-6xl space-y-6">
        <div className="rounded-[2rem] border border-black/5 bg-white/80 p-8 shadow-card backdrop-blur">
          <p className="text-sm uppercase tracking-[0.25em] text-black/45">Result</p>
          <h1 className="mt-4 text-3xl font-semibold md:text-4xl">
            コーディネート提案
          </h1>
          <p className="mt-4 text-sm leading-7 text-black/65">
            入力内容: {prompt}
          </p>
        </div>

        <CoordinateResult result={result} />
      </div>
    </main>
  );
}
