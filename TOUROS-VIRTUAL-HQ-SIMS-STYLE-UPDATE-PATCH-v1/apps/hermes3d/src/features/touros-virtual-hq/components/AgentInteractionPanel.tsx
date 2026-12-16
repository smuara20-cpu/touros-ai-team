"use client";

import type { TourosAgent } from "../types";

export function AgentInteractionPanel({
  agent, onClose,
}: { agent: TourosAgent | null; onClose: () => void }) {
  if (!agent) return null;
  const progress = Math.max(0, Math.min(100, agent.progress ?? 0));
  return (
    <aside className="touros-agent-panel" aria-label={`Detail agent ${agent.name}`}>
      <header>
        <div><strong>{agent.name}</strong><small>{agent.role}</small></div>
        <button type="button" onClick={onClose} aria-label="Tutup panel">×</button>
      </header>
      <dl>
        <div><dt>Status</dt><dd>{agent.status}</dd></div>
        <div><dt>Departemen</dt><dd>{agent.department ?? "—"}</dd></div>
        <div><dt>Tugas aktif</dt><dd>{agent.currentTask ?? "Tidak ada tugas aktif"}</dd></div>
        <div><dt>Tugas menunggu</dt><dd>{agent.waitingTasks ?? 0}</dd></div>
        <div><dt>Tugas selesai</dt><dd>{agent.completedTasks ?? 0}</dd></div>
        <div><dt>Aktivitas terakhir</dt><dd>{agent.lastActivity ?? "Belum ada data"}</dd></div>
      </dl>
      <div className="touros-progress"><span style={{ width: `${progress}%` }} /></div>
      <small>{progress}% progress · {agent.helpNeeded ? "Memerlukan bantuan" : "Tidak meminta bantuan"}</small>
      <p className="touros-panel-note">Panel ini menampilkan data runtime. Aksi yang mengubah tugas atau keputusan harus melalui otorisasi dan Approval Engine.</p>
    </aside>
  );
}
