
import type {
  AnalysisRequest,
  AnalysisResponse
} from "../types/analysis";

const API_BASE_URL =
  import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function checkHealth() {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/health`
  );

  if (!response.ok) {
    throw new Error("Backend health check failed.");
  }

  return response.json();
}

export async function analyzeRequest(
  request: AnalysisRequest
): Promise<AnalysisResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/analyses`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(request)
    }
  );

  const data = await response.json().catch(() => null);

  if (!response.ok) {
    throw new Error(
      data?.error?.message ||
      "Unable to analyse your request."
    );
  }

  return data as AnalysisResponse;
}
