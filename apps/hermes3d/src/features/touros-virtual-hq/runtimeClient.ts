import type { TourosAgent, TourosRuntimeEvent, TourosRuntimeSnapshot } from "./types";

export type RuntimeClientOptions = {
  baseUrl?: string;
  pollMs?: number;
  onSnapshot: (snapshot: TourosRuntimeSnapshot) => void;
  onError?: (error: Error) => void;
};

const asArray = <T,>(value: unknown, key: string): T[] => {
  if (Array.isArray(value)) return value as T[];
  if (value && typeof value === "object" && Array.isArray((value as Record<string, unknown>)[key])) {
    return (value as Record<string, unknown>)[key] as T[];
  }
  return [];
};

/**
 * Local FastAPI bridge. The current runtime exposes REST polling endpoints,
 * not a WebSocket/SSE stream. A 2.5s poll gives near-real-time UI updates.
 * Keep this client read-only: task submission/approval is intentionally separate.
 */
export function startTourosRuntimeClient(options: RuntimeClientOptions): () => void {
  const baseUrl = (options.baseUrl ?? "http://127.0.0.1:8000").replace(/\/$/, "");
  const pollMs = Math.max(1000, options.pollMs ?? 2500);
  let stopped = false;
  let timer: ReturnType<typeof setTimeout> | undefined;

  const poll = async () => {
    try {
      const [healthRes, agentsRes, tasksRes, eventsRes] = await Promise.all([
        fetch(`${baseUrl}/health`, { cache: "no-store" }),
        fetch(`${baseUrl}/agents`, { cache: "no-store" }),
        fetch(`${baseUrl}/tasks`, { cache: "no-store" }),
        fetch(`${baseUrl}/events?limit=200`, { cache: "no-store" }),
      ]);
      if (![healthRes, agentsRes, tasksRes, eventsRes].every((r) => r.ok)) {
        throw new Error("FastAPI runtime mengembalikan respons non-OK.");
      }
      const [health, agentsBody, tasksBody, eventsBody] = await Promise.all([
        healthRes.json(), agentsRes.json(), tasksRes.json(), eventsRes.json(),
      ]);
      const agents = asArray<TourosAgent>(agentsBody, "agents");
      const tasks = asArray<Record<string, unknown>>(tasksBody, "tasks");
      const events = asArray<TourosRuntimeEvent>(eventsBody, "events");
      options.onSnapshot({
        mode: health?.mode === "simulation" ? "simulation" : "connected",
        agents, tasks, events, lastUpdated: new Date().toISOString(),
      });
    } catch (cause) {
      options.onError?.(cause instanceof Error ? cause : new Error(String(cause)));
      options.onSnapshot({
        mode: "offline", agents: [], tasks: [], events: [],
        lastUpdated: new Date().toISOString(),
      });
    } finally {
      if (!stopped) timer = setTimeout(poll, pollMs);
    }
  };

  void poll();
  return () => { stopped = true; if (timer) clearTimeout(timer); };
}
