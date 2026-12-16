"use client";

import { useMemo, useState } from "react";
import { useTourosRuntime } from "../useTourosRuntime";
import type { TourosAgent } from "../types";
import { AgentActivityBubble } from "./AgentActivityBubble";
import { AgentInteractionPanel } from "./AgentInteractionPanel";
import { NotificationCenter } from "./NotificationCenter";

export function TourosVirtualHQOverlay({ runtimeUrl }: { runtimeUrl?: string }) {
  const runtime = useTourosRuntime(runtimeUrl);
  const [selected, setSelected] = useState<TourosAgent | null>(null);
  const agents = useMemo(() => runtime.agents, [runtime.agents]);

  return (
    <section className="touros-vhq-overlay">
      <header className="touros-vhq-status">
        <strong>TOUROS Command Center</strong>
        <span data-mode={runtime.mode}>{runtime.mode === "connected" ? "Runtime connected" : runtime.mode === "simulation" ? "Simulation mode" : "Runtime offline"}</span>
        <small>{runtime.lastUpdated ? `Update ${new Date(runtime.lastUpdated).toLocaleTimeString()}` : "Menunggu runtime"}</small>
      </header>
      <div className="touros-vhq-agent-list">
        {agents.map((agent) => <AgentActivityBubble key={agent.id} agent={agent} onOpen={setSelected} />)}
      </div>
      <AgentInteractionPanel agent={selected} onClose={() => setSelected(null)} />
      <NotificationCenter events={runtime.events} />
      {runtime.error && <p role="status">Runtime: {runtime.error}</p>}
      {runtime.mode === "simulation" && <p className="touros-vhq-disclaimer">Data berasal dari runtime simulasi lokal; bukan bukti autentikasi Archon atau approval produksi.</p>}
    </section>
  );
}
