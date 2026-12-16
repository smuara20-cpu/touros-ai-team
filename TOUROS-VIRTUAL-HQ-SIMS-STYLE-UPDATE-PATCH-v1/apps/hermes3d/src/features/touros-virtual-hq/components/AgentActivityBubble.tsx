"use client";

import type { TourosAgent } from "../types";

const statusLabel: Record<string, string> = {
  idle: "Standby", working: "Sedang bekerja", waiting: "Menunggu",
  review: "Menunggu QC", blocked: "Terkendala", completed: "Selesai",
};

export function AgentActivityBubble({
  agent, onOpen,
}: { agent: TourosAgent; onOpen: (agent: TourosAgent) => void }) {
  const progress = Math.max(0, Math.min(100, agent.progress ?? 0));
  return (
    <button
      type="button"
      className="touros-agent-bubble"
      aria-label={`Buka detail ${agent.name}`}
      onClick={() => onOpen(agent)}
      title={`${agent.name} · ${statusLabel[agent.status] ?? agent.status}`}
    >
      <span className={`touros-status-dot is-${agent.status}`} />
      <span className="touros-agent-bubble__identity">
        <strong>{agent.name}</strong>
        <small>{agent.currentTask || statusLabel[agent.status] || agent.status}</small>
      </span>
      <span className="touros-agent-bubble__progress">{progress}%</span>
    </button>
  );
}
