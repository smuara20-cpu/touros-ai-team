export type TourosAgentStatus = "idle" | "working" | "waiting" | "review" | "blocked" | "completed";
export type TourosEventType =
  | "task.started" | "task.progress" | "task.completed" | "task.help_requested"
  | "task.collaboration" | "task.blocked" | "qc.result" | "approval.required";

export type TourosAgent = {
  id: string; name: string; role: string; department?: string;
  status: TourosAgentStatus; currentTask?: string; progress?: number;
  lastActivity?: string; waitingTasks?: number; completedTasks?: number;
  helpNeeded?: boolean; avatarVariant?: string; color?: string;
};

export type TourosRuntimeEvent = {
  id?: string; type: TourosEventType | string; agent_id?: string;
  task_id?: string; message?: string; created_at?: string; timestamp?: string;
  payload?: Record<string, unknown>;
};

export type TourosRuntimeSnapshot = {
  mode: "simulation" | "connected" | "offline";
  agents: TourosAgent[];
  tasks: Array<Record<string, unknown>>;
  events: TourosRuntimeEvent[];
  lastUpdated: string;
};
