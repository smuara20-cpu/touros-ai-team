import { NextResponse } from "next/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const RUNTIME_URL =
  process.env.TOUROS_RUNTIME_URL ?? "http://127.0.0.1:8000";

export async function GET() {
  try {
    const response = await fetch(`${RUNTIME_URL}/agents`, {
      method: "GET",
      headers: { Accept: "application/json" },
      cache: "no-store",
      signal: AbortSignal.timeout(10000),
    });

    if (!response.ok) {
      return NextResponse.json(
        {
          success: false,
          error: `TOUROS runtime returned HTTP ${response.status}`,
        },
        { status: 502 }
      );
    }

    const data: unknown = await response.json();

    if (
      !data ||
      typeof data !== "object" ||
      !("agents" in data) ||
      !Array.isArray(data.agents)
    ) {
      return NextResponse.json(
        { success: false, error: "Invalid TOUROS registry response" },
        { status: 502 }
      );
    }

    return NextResponse.json(
      { success: true, ...data },
      { headers: { "Cache-Control": "no-store" } }
    );
  } catch (error) {
    const message =
      error instanceof Error ? error.message : "Unknown runtime error";

    return NextResponse.json(
      { success: false, error: message },
      { status: 503 }
    );
  }
}
