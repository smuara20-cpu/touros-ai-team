import { NextResponse } from "next/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

type TourosChatRequest = {
  instruction?: string;
};

const MAX_INSTRUCTION_CHARS = 3000;

const normalizeInstruction = (value: string | undefined): string =>
  (value ?? "").replace(/\s+/g, " ").trim();

export async function POST(request: Request) {
  try {
    const body = (await request.json()) as TourosChatRequest;
    const instruction = normalizeInstruction(body.instruction);

    if (!instruction) {
      return NextResponse.json(
        { error: "instruction is required." },
        { status: 400 },
      );
    }

    if (instruction.length > MAX_INSTRUCTION_CHARS) {
      return NextResponse.json(
        { error: `instruction exceeds ${MAX_INSTRUCTION_CHARS} characters.` },
        { status: 400 },
      );
    }

    const runtimeUrl = (
      process.env.TOUROS_RUNTIME_URL ?? "http://127.0.0.1:8000"
    ).replace(/\/+$/, "");

    const upstream = await fetch(
      `${runtimeUrl}/orchestrator/proposals`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({ instruction }),
        cache: "no-store",
        signal: AbortSignal.timeout(15000),
      },
    );

    const responseText = await upstream.text();

    let data: unknown;
    try {
      data = responseText ? JSON.parse(responseText) : {};
    } catch {
      return NextResponse.json(
        { error: "TOUROS runtime returned an invalid response." },
        { status: 502 },
      );
    }

    if (!upstream.ok) {
      return NextResponse.json(
        {
          error: "TOUROS runtime rejected the proposal request.",
          upstreamStatus: upstream.status,
          details: data,
        },
        { status: upstream.status >= 500 ? 502 : upstream.status },
      );
    }

    return NextResponse.json(
      { success: true, proposal: data },
      { headers: { "Cache-Control": "no-store" } },
    );
  } catch (error) {
    const message =
      error instanceof Error ? error.message : "Unknown server error.";

    return NextResponse.json(
      {
        error: "Unable to contact TOUROS runtime.",
        details: message,
      },
      { status: 502 },
    );
  }
}
