import { Suspense } from "react";
import { RunningAvatarLoader } from "@/features/agents/components/RunningAvatarLoader";
import { AgentStoreProvider } from "@/features/agents/state/store";
import AgentsPageScreen from "@/features/agents/screens/AgentsPageScreen";

function AgentsLoadingFallback() {
  return (
    <div
      className="flex h-full w-full items-center justify-center bg-background"
      aria-label="Loading agents"
      role="status"
    >
      <RunningAvatarLoader
        size={28}
        trackWidth={76}
        label="Loading agents..."
        labelClassName="text-muted-foreground"
      />
    </div>
  );
}

export default function AgentsPage() {
  return (
    <AgentStoreProvider>
      <Suspense fallback={<AgentsLoadingFallback />}>
        <AgentsPageScreen />
      </Suspense>
    </AgentStoreProvider>
  );
}