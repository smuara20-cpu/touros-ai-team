"use client";

import { useMemo, useState } from "react";
import type { TourosRuntimeEvent } from "../types";

const label = (type: string) => ({
  "task.started": "Tugas dimulai", "task.progress": "Progress diperbarui",
  "task.completed": "Tugas selesai", "task.help_requested": "Permintaan bantuan",
  "task.collaboration": "Kolaborasi agent", "task.blocked": "Tugas terhambat",
  "qc.result": "Hasil QC", "approval.required": "Menunggu approval",
}[type] ?? type);

export function NotificationCenter({ events }: { events: TourosRuntimeEvent[] }) {
  const [filter, setFilter] = useState("all");
  const filtered = useMemo(() => filter === "all" ? events : events.filter((e) => e.type === filter), [events, filter]);
  const filters = ["all", "task.started", "task.completed", "task.help_requested", "task.collaboration", "task.blocked", "qc.result", "approval.required"];
  return (
    <section className="touros-notification-center" aria-label="Notification Center">
      <header><strong>Notification Center</strong><span>{filtered.length} event</span></header>
      <nav aria-label="Filter notifikasi">
        {filters.map((value) => <button key={value} type="button" aria-pressed={filter === value} onClick={() => setFilter(value)}>{value === "all" ? "Semua" : label(value)}</button>)}
      </nav>
      <ol>
        {filtered.slice().reverse().map((event, index) => (
          <li key={event.id ?? `${event.type}-${event.task_id ?? "event"}-${index}`}>
            <strong>{label(event.type)}</strong>
            <span>{event.message ?? event.agent_id ?? "Aktivitas runtime"}</span>
            <small>{event.created_at ?? event.timestamp ?? ""}</small>
          </li>
        ))}
        {filtered.length === 0 && <li>Belum ada notifikasi untuk filter ini.</li>}
      </ol>
    </section>
  );
}
