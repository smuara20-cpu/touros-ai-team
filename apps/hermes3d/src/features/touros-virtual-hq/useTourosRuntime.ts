"use client";

import { useEffect, useState } from "react";
import { startTourosRuntimeClient } from "./runtimeClient";
import type { TourosRuntimeSnapshot } from "./types";

const EMPTY: TourosRuntimeSnapshot = {
  mode: "offline", agents: [], tasks: [], events: [], lastUpdated: "",
};

export function useTourosRuntime(baseUrl?: string, pollMs = 2500) {
  const [snapshot, setSnapshot] = useState<TourosRuntimeSnapshot>(EMPTY);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => startTourosRuntimeClient({
    baseUrl, pollMs, onSnapshot: setSnapshot,
    onError: (err) => setError(err.message),
  }), [baseUrl, pollMs]);

  return { ...snapshot, error };
}
