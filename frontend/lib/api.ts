import type { CoordinateResponse } from "@/types";

export type CoordinateRequest = {
  prompt: string;
};

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export async function requestCoordinate(
  payload: CoordinateRequest
): Promise<CoordinateResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/coordinate`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(payload),
    cache: "no-store"
  });

  if (!response.ok) {
    throw new Error(`コーディネート生成に失敗しました: ${response.status}`);
  }

  return (await response.json()) as CoordinateResponse;
}
